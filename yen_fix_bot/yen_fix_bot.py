#!/usr/bin/env python3
"""Yen-fix PAPER trader + journal.   Short USDJPY at 09:55 Tokyo (00:55 UTC), close 10:30 Tokyo (01:30 UTC), settlement days only.

  python yen_fix_bot.py calendar [--months 4]     write upcoming_calendar.md (trade days + Japanese holidays)
  python yen_fix_bot.py entry                     Telegram SELL signal (price now, stop price, lot sizes, times in your local time) - run ~3 min before the entry
  python yen_fix_bot.py exit                      Telegram BUY-BACK reminder with the paper result so far - run ~2 min before the exit
  python yen_fix_bot.py alert                     same as entry (kept for old cron jobs)
  python yen_fix_bot.py settle [--date YYYY-MM-DD] fetch the 5-minute bars, compute the paper trade, journal it (also back-fills missed days)
  python yen_fix_bot.py summary                   print stats vs the backtest
  python yen_fix_bot.py auto                      picks entry (00:00-00:59 UTC) / exit (01:00-01:39 UTC) / settle (later) from the clock, so one payload serves all cron-job.org jobs

Options for testing: --data-file path.jsonl  (use local 5m candles instead of Twelve Data), --now "YYYY-MM-DD HH:MM" (pretend it is this UTC time)
Nothing here places real orders. All prices are the 5-minute candle OPEN at the entry / exit time (that is how the backtest worked).
"""
import os, sys, json, csv, math, argparse, time
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import jp_calendar as jc

CFG = json.load(open(os.path.join(HERE, "config.json")))
JOURNAL_DIR = os.path.join(HERE, "journal"); CSV_PATH = os.path.join(JOURNAL_DIR, "trades.csv"); MD_PATH = os.path.join(JOURNAL_DIR, "journal.md")
ACCTS = CFG["accounts"]
COLS = (["date", "weekday", "status", "rule", "flags", "entry_time_utc", "entry_price", "exit_time_utc", "exit_price", "stop_price", "stop_hit",
         "gross_bp", "cost_bp", "net_bp", "net_pips", "pre_fix_move_bp"]
        + [c for a in ACCTS for c in (f"usd_{a['name']}", f"bal_{a['name']}")] + ["notes"])
# what the backtest said (USDJPY 2010-2026, 1,202 trades) - the journal compares itself with this
BENCH = {"win_pct": 59.2, "avg_net_bp_file_costs": 1.93, "avg_net_bp_1pip": 1.46}


def utc(day, hhmm): return datetime.strptime(f"{day} {hhmm}", "%Y-%m-%d %H:%M")      # naive UTC
TZNAME = CFG.get("display_tz", "Africa/Lagos"); TZ = ZoneInfo(TZNAME); TZLABEL = TZNAME.split("/")[-1].replace("_", " ")


def loc(day, hhmm):
    """UTC 'hh:mm' on `day` -> local clock string for messages, e.g. '1:55 AM' (adds the weekday if the local date differs)."""
    t = utc(day, hhmm).replace(tzinfo=timezone.utc).astimezone(TZ)
    out = t.strftime("%I:%M %p").lstrip("0")
    return out if t.date().isoformat() == day else f"{t:%a} {out}"


def live_price():
    import requests
    key = os.environ.get("TWELVE_DATA_KEY") or os.environ.get("TWELVE_API_KEY")
    r = requests.get("https://api.twelvedata.com/price", params=dict(symbol=CFG["symbol"], apikey=key), timeout=20).json()
    if "price" not in r: raise RuntimeError(r.get("message", "no price"))
    return float(r["price"])


# ---------------------------------------------------------------- data
def fetch_bars(day, data_file=None):
    """Return {datetime(naive UTC): (open, high, low, close)} for 00:15-01:45 UTC on `day`."""
    lo, hi = utc(day, "00:15"), utc(day, "01:45")
    out = {}
    if data_file:
        for line in open(data_file):
            r = json.loads(line); t = datetime.strptime(r["datetime"], "%Y-%m-%d %H:%M:%S")
            if lo <= t <= hi: out[t] = tuple(float(r[k]) for k in ("open", "high", "low", "close"))
        return out
    import requests
    key = os.environ.get("TWELVE_DATA_KEY") or os.environ.get("TWELVE_API_KEY")
    if not key: raise RuntimeError("no TWELVE_DATA_KEY in environment")
    for attempt in range(3):
        r = requests.get("https://api.twelvedata.com/time_series", timeout=40, params=dict(
            symbol=CFG["symbol"], interval="5min", start_date=lo.strftime("%Y-%m-%d %H:%M:%S"), end_date=hi.strftime("%Y-%m-%d %H:%M:%S"),
            timezone="UTC", order="asc", outputsize=60, apikey=key)).json()
        if r.get("status") == "error":
            if r.get("code") == 429: time.sleep(65); continue
            raise RuntimeError(f"Twelve Data: {r.get('message')}")
        for v in r.get("values", []):
            out[datetime.strptime(v["datetime"], "%Y-%m-%d %H:%M:%S")] = tuple(float(v[k]) for k in ("open", "high", "low", "close"))
        return out
    raise RuntimeError("Twelve Data rate limit")


# ---------------------------------------------------------------- the trade
def compute(day, bars):
    """Paper-trade the short. Returns dict of journal fields (status OK / DATA_GAP)."""
    t_in, t_out = utc(day, CFG["entry_utc"]), utc(day, CFG["exit_utc"])
    step = timedelta(minutes=5); path_bars = []; t = t_in
    while t < t_out: path_bars.append(t); t += step
    if t_in not in bars or t_out not in bars: return dict(status="DATA_GAP", notes=f"missing entry/exit candle ({t_in:%H:%M} or {t_out:%H:%M} UTC)")
    missing = [b for b in path_bars if b not in bars]
    if len(missing) > 1: return dict(status="DATA_GAP", notes=f"{len(missing)} candles missing between entry and exit")
    entry = bars[t_in][0]; stop = entry * (1 + CFG["stop_pct"] / 100); exit_p, exit_t, hit = bars[t_out][0], t_out, False
    for b in path_bars:
        if b in bars and bars[b][1] >= stop:                       # stop on the candle's high; gap-aware fill
            exit_p, exit_t, hit = max(bars[b][0], stop), b, True; break
    gross = 1e4 * math.log(entry / exit_p); cost = CFG["cost_pips"] * 0.01 / entry * 1e4
    acct_usd = {a["name"]: round((a["lots"] * 100000 * (entry - exit_p) - a["lots"] * 100000 * CFG["cost_pips"] * 0.01) / exit_p, 2) for a in ACCTS}
    pre = None; t0 = utc(day, "00:30")
    if t0 in bars: pre = 1e4 * math.log(entry / bars[t0][0])
    path = [(b.strftime("%H:%M"), 1e4 * math.log(bars[b][0] / entry)) for b in sorted(bars) if utc(day, "00:30") <= b <= utc(day, "01:35")]
    return dict(status="OK", entry_time_utc=t_in.strftime("%H:%M"), entry_price=round(entry, 3), exit_time_utc=exit_t.strftime("%H:%M"), exit_price=round(exit_p, 3),
                stop_price=round(stop, 3), stop_hit=hit, gross_bp=round(gross, 2), cost_bp=round(cost, 2), net_bp=round(gross - cost, 2),
                net_pips=round((entry - exit_p) / 0.01 - CFG["cost_pips"], 1), pre_fix_move_bp=None if pre is None else round(pre, 2),
                notes="stop hit" if hit else "", _path=path, _acct=acct_usd, **{f"usd_{k}": v for k, v in acct_usd.items()})


# ---------------------------------------------------------------- journal files
def read_rows():
    if not os.path.exists(CSV_PATH): return []
    return list(csv.DictReader(open(CSV_PATH)))


def write_rows(rows):
    os.makedirs(JOURNAL_DIR, exist_ok=True)
    with open(CSV_PATH, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS, extrasaction="ignore"); w.writeheader()
        bal = {a["name"]: float(a["start_balance"]) for a in ACCTS}
        for r in sorted(rows, key=lambda r: r["date"]):
            if r["status"] == "OK":
                for a in ACCTS: bal[a["name"]] += float(r[f"usd_{a['name']}"]); r[f"bal_{a['name']}"] = round(bal[a["name"]], 2)
            w.writerow(r)


def md_entry(day, d, res, rule, fl, recorded=None):
    wd = jc.WEEKDAYS[d.weekday()]
    L = [f"\n## {day} ({wd}) - {rule}", ""]
    if recorded: L += [f"*Back-filled: this trade day had already passed when the bot first saw it. Journaled {recorded} UTC from the 5-minute candles (a paper calculation, not a live fill).*", ""]
    if fl: L += [f"**Flags:** " + " | ".join(fl), ""]
    if res["status"] != "OK": return "\n".join(L + [f"**{res['status']}** - {res['notes']}", ""])
    verdict = "WIN" if res["net_bp"] > 0 else "LOSS"
    L += [f"- **{verdict}**: sold {res['entry_price']} at {loc(day, res['entry_time_utc'])} {TZLABEL} ({res['entry_time_utc']} UTC), bought back {res['exit_price']} at {loc(day, res['exit_time_utc'])} {TZLABEL} ({res['exit_time_utc']} UTC)"
          + (" (STOP HIT)" if res["stop_hit"] else ""),
          f"- Gross {res['gross_bp']:+.2f} bp, cost {res['cost_bp']:.2f} bp, **net {res['net_bp']:+.2f} bp = {res['net_pips']:+.1f} pips**",
          "- Accounts: " + " | ".join(f"${a['name']} ({a['lots']} lot) {res['_acct'][a['name']]:+.2f}" for a in ACCTS),
          f"- Move into the fix (00:30 -> 00:55 UTC = {loc(day, '00:30')} -> {loc(day, '00:55')} {TZLABEL}): " + ("n/a" if res["pre_fix_move_bp"] is None else f"{res['pre_fix_move_bp']:+.1f} bp (positive = USDJPY rose before the fix, what the pattern expects)"),
          f"- USDJPY path vs entry price, {TZLABEL} time (bp, negative = fell = good for the short): " + ", ".join(f"{loc(day, t)} {v:+.1f}" for t, v in res["_path"] if t >= "00:55"),
          "", "My notes: ", ""]
    return "\n".join(L)


def append_md(text):
    os.makedirs(JOURNAL_DIR, exist_ok=True)
    if not os.path.exists(MD_PATH):
        open(MD_PATH, "w").write("# Yen fix paper-trading journal\n\nShort USDJPY 09:55 -> 10:30 Tokyo on settlement days. Auto-written by yen_fix_bot.py; add your own notes under 'My notes'.\n")
    open(MD_PATH, "a").write(text)


# ---------------------------------------------------------------- commands
def cmd_settle(a):
    now = datetime.strptime(a.now, "%Y-%m-%d %H:%M") if a.now else datetime.now(timezone.utc).replace(tzinfo=None)
    rows = read_rows(); done = {r["date"] for r in rows if r["status"] == "OK"}; newly = []
    if a.date: days = [datetime.strptime(a.date, "%Y-%m-%d").date()]
    else: days = [now.date() - timedelta(days=k) for k in range(int(CFG["backfill_days"]), -1, -1)]
    for d in days:
        day = d.isoformat(); rule = jc.rule_day(d)
        if not rule or day in done: continue
        if now < utc(day, "01:40"): print(f"{day}: too early, exit candle not closed yet"); continue
        fl = jc.flags(d)
        if fl and CFG["skip_flagged_days"]:
            rows = [r for r in rows if r["date"] != day] + [dict(date=day, weekday=jc.WEEKDAYS[d.weekday()], status="SKIPPED_FLAG", rule=rule, flags=" | ".join(fl), notes="skip_flagged_days=true")]
            continue
        try: res = compute(day, fetch_bars(day, a.data_file))
        except Exception as e: res = dict(status="DATA_GAP", notes=str(e)[:160])
        print(f"{day}: {res['status']}", "" if res["status"] != "OK" else f"net {res['net_bp']:+.2f} bp")
        rec = None if d == now.date() else f"{now:%Y-%m-%d %H:%M}"
        if rec and res["status"] == "OK": res["notes"] = (res.get("notes") or "") + f" back-filled {rec} UTC"
        row = dict(res); row.update(date=day, weekday=jc.WEEKDAYS[d.weekday()], rule=rule, flags=" | ".join(fl))
        rows = [r for r in rows if r["date"] != day]; rows.append(row)
        if res["status"] == "OK": append_md(md_entry(day, d, res, rule, fl, rec)); newly.append((day, rec))
    write_rows(rows); cmd_summary(a)
    for day, rec in newly:
        r = next(r for r in read_rows() if r["date"] == day); won = float(r["net_bp"]) > 0
        msg = (f"{'🟢 WIN' if won else '🔴 LOSS'} - yen fix paper trade {day}{' (back-filled)' if rec else ''}\n"
               f"Sold {r['entry_price']} at {loc(day, r['entry_time_utc'])} -> bought back {r['exit_price']} at {loc(day, r['exit_time_utc'])} ({TZLABEL})" + (" - STOP HIT" if r["stop_hit"] == "True" else "") + "\n"
               f"Net {float(r['net_pips']):+.1f} pips ({float(r['net_bp']):+.2f} bp) after {CFG['cost_pips']} pip cost\n"
               + " | ".join(f"${ac['name']}: {float(r['usd_' + ac['name']]):+.2f} -> {float(r['bal_' + ac['name']]):,.2f}" for ac in ACCTS))
        print(msg); send_telegram(msg)


def cmd_summary(a):
    ok = [r for r in read_rows() if r["status"] == "OK"]
    if not ok: print("No completed paper trades yet."); return
    bp = [float(r["net_bp"]) for r in ok]; n = len(ok)
    sd = (sum((x - sum(bp) / n) ** 2 for x in bp) / max(n - 1, 1)) ** 0.5
    print(f"\nPAPER RESULTS  ({n} trades, cost {CFG['cost_pips']} pip)   win rate {sum(1 for x in bp if x > 0) / n * 100:.0f}%   avg {sum(bp) / n:+.2f} bp   t-stat {sum(bp) / n / sd * n ** .5 if sd else 0:.1f}")
    for ac in ACCTS:
        bal = float(ac["start_balance"]); peak = bal; dd = 0
        for r in ok:
            bal += float(r[f"usd_{ac['name']}"]); peak = max(peak, bal); dd = max(dd, (peak - bal) / peak * 100)
        print(f"  ${ac['name']:>3} acct ({ac['lots']:.2f} lot): balance ${bal:>10,.2f}  net {bal - ac['start_balance']:+10,.2f}  ({(bal / ac['start_balance'] - 1) * 100:+.1f}%)  max drawdown {dd:.1f}%")
    print(f"  backtest benchmark: win {BENCH['win_pct']}%, avg {BENCH['avg_net_bp_1pip']:+.2f} bp at 1 pip cost (needs 30+ trades before comparing means anything)")
    fl = [float(r["net_bp"]) for r in ok if r["flags"]]; nf = [float(r["net_bp"]) for r in ok if not r["flags"]]
    if fl: print(f"  flagged (holiday-related) days: {len(fl)} trades avg {sum(fl) / len(fl):+.2f} bp | normal days: {len(nf)} trades avg {(sum(nf) / len(nf)) if nf else 0:+.2f} bp")


def send_telegram(text):
    tok, chat = os.environ.get("TELEGRAM_TOKEN"), os.environ.get("TELEGRAM_CHAT_ID")
    if not (tok and chat): print("(no Telegram secrets - printing only)"); return
    import requests
    requests.post(f"https://api.telegram.org/bot{tok}/sendMessage", data=dict(chat_id=chat, text=text), timeout=20)


def _now(a): return datetime.strptime(a.now, "%Y-%m-%d %H:%M") if a.now else datetime.now(timezone.utc).replace(tzinfo=None)


def cmd_entry(a):
    now = _now(a); d = now.date(); day = d.isoformat(); rule = jc.rule_day(d)
    if not rule: print(f"{d}: not a trade day"); return
    t_in, t_out = utc(day, CFG["entry_utc"]), utc(day, CFG["exit_utc"])
    if now >= t_out: print("Too late - the trade window has already closed."); return
    fl = jc.flags(d)
    try: px = float(a.price) if a.price else live_price()
    except Exception as e: px = None; print("price unavailable:", e)
    mins = int((t_in - now).total_seconds() // 60)
    when = f"in ~{mins} min" if mins > 0 else ("NOW" if mins > -3 else f"{-mins} min AGO - you are late")
    L = [f"🔻 SELL USDJPY (paper) - yen fix", f"{d:%a %d %b %Y}, settlement day ({rule})", "",
         f"SELL at {loc(day, CFG['entry_utc'])} {TZLABEL} ({when})",
         f"Price now: {px:.3f}" if px else "Price now: unavailable (use your platform price)",
         (f"Stop loss: {px * (1 + CFG['stop_pct'] / 100):.3f}  ({CFG['stop_pct']}% above; if your fill differs use fill x {1 + CFG['stop_pct'] / 100:.3f})" if px else f"Stop loss: {CFG['stop_pct']}% above your entry"),
         f"BUY BACK at {loc(day, CFG['exit_utc'])} {TZLABEL}", "",
         "Sizes: " + " | ".join(f"${ac['name']} {ac['lots']:.2f} lot" for ac in ACCTS)]
    if fl: L += [""] + ["! " + x for x in fl]
    if mins < -5: L += ["", "Late: the fix has already started. The journal still records the trade from the candles."]
    msg = "\n".join(L); print(msg); send_telegram(msg)


def cmd_exit(a):
    now = _now(a); d = now.date(); day = d.isoformat()
    if not jc.rule_day(d): print(f"{d}: not a trade day"); return
    t_in, t_out = utc(day, CFG["entry_utc"]), utc(day, CFG["exit_utc"])
    try: bars = {t: v for t, v in fetch_bars(day, a.data_file).items() if t + timedelta(minutes=5) <= now}
    except Exception as e: bars = {}; print("candles unavailable:", e)
    entry = bars[t_in][0] if t_in in bars else None
    try: px = float(a.price) if a.price else live_price()
    except Exception as e: px = None; print("price unavailable:", e)
    mins = int((t_out - now).total_seconds() // 60)
    L = [f"⏰ BUY BACK USDJPY at {loc(day, CFG['exit_utc'])} {TZLABEL}" + (f" (in ~{mins} min)" if mins > 0 else " (NOW)")]
    if entry:
        stop = entry * (1 + CFG["stop_pct"] / 100)
        hit = next((t for t in sorted(bars) if t >= t_in and bars[t][1] >= stop), None)
        L.append(f"Entry (candle open at {loc(day, CFG['entry_utc'])}): {entry:.3f}")
        if px: L.append(f"Price now: {px:.3f}  ->  paper result so far {(entry - px) / 0.01 - CFG['cost_pips']:+.1f} pips (short, after {CFG['cost_pips']} pip cost)")
        if hit: L += ["", f"STOP LOSS ({stop:.3f}) was hit at {loc(day, hit.strftime('%H:%M'))} {TZLABEL}: the trade is already closed, nothing to do."]
    else: L.append("Entry candle not available yet (the journal will still compute it).")
    msg = "\n".join(L); print(msg); send_telegram(msg)


def cmd_alert(a): cmd_entry(a)


def cmd_calendar(a):
    start = datetime.strptime(a.now, "%Y-%m-%d %H:%M").date() if a.now else datetime.now(timezone.utc).date()
    end = start + timedelta(days=int(a.months * 30.5))
    L = [f"# Yen fix calendar: {start} to {end}", "", "Generated by `yen_fix_bot.py calendar`. Trade days follow the backtested rule; Japanese holidays are FLAGGED only (holidays were not part of the backtest).", "",
         "## Japanese holidays in this window", ""]
    for d, n in jc.holidays_between(start, end): L.append(f"- **{d:%a %Y-%m-%d}** - {n}")
    L += ["", "## Trade days (short USDJPY 00:55 UTC -> 01:30 UTC)", "", "| Date | Day | Rule | Flags |", "|---|---|---|---|"]
    for d, r, fl in jc.upcoming(start, end):
        L.append(f"| {d} | {jc.WEEKDAYS[d.weekday()]} | {r} | {'; '.join(fl) if fl else ''} |")
    L += ["", "Rule: weekday with day-of-month 5/10/15/20/25/30, or the Friday before a weekend that has such a day-of-month."]
    open(os.path.join(HERE, "upcoming_calendar.md"), "w").write("\n".join(L) + "\n"); print("\n".join(L))


def cmd_auto(a):
    now = _now(a); m = now.hour * 60 + now.minute
    mode = "entry" if m < 60 else ("exit" if m < 100 else "settle")
    print(f"auto mode at {now:%Y-%m-%d %H:%M} UTC -> {mode}")
    {"entry": cmd_entry, "exit": cmd_exit, "settle": cmd_settle}[mode](a)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("cmd", choices=["calendar", "alert", "entry", "exit", "settle", "summary", "auto"])
    p.add_argument("--date"); p.add_argument("--price"); p.add_argument("--data-file"); p.add_argument("--now"); p.add_argument("--months", type=float, default=4)
    a = p.parse_args(); {"calendar": cmd_calendar, "alert": cmd_alert, "entry": cmd_entry, "exit": cmd_exit, "settle": cmd_settle, "summary": cmd_summary, "auto": cmd_auto}[a.cmd](a)
