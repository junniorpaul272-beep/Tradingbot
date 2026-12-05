"""Optional: download from Twelve Data (free key: twelvedata.com/register) in your existing file format.
Limits on the free plan: 8 requests/min, 800/day, 5000 bars/request. The script is resumable:
if it stops (daily limit), run it again tomorrow and it continues further back in time.
Usage:  TWELVE_API_KEY=xxx python download_twelvedata.py EUR/USD 5min
        (symbols: EUR/USD EUR/JPY AUD/USD USD/JPY XAU/USD   intervals: 5min 15min 1h)
Gold (XAU/USD) may not be included on the free plan - if you get an error, use the Dukascopy workflow.
"""
import os, sys, json, time, requests
from datetime import datetime, timedelta

sym, interval = sys.argv[1], sys.argv[2]
key = os.environ["TWELVE_API_KEY"]
tag = {"5min": "5m", "15min": "15m", "1h": "1h"}[interval]
fname = f"{sym.replace('/','')}_{tag}_jsonl.txt"
rows = {}
if os.path.exists(fname):
    for line in open(fname):
        r = json.loads(line); rows[r["datetime"]] = r
STOP = "2020-01-01 00:00:00"

def save():
    with open(fname, "w") as f:
        for k in sorted(rows): f.write(json.dumps(rows[k]) + "\n")

end = (datetime.strptime(min(rows), "%Y-%m-%d %H:%M:%S") - timedelta(seconds=1)).strftime("%Y-%m-%d %H:%M:%S") if rows else None
page = 0
while True:
    p = dict(symbol=sym, interval=interval, outputsize=5000, timezone="UTC", order="desc", apikey=key)
    if end: p["end_date"] = end
    j = requests.get("https://api.twelvedata.com/time_series", params=p, timeout=60).json()
    if j.get("status") == "error":
        code = j.get("code")
        if code == 429 and "minute" in j.get("message", "").lower():
            time.sleep(65); continue
        print("API said:", j.get("message")); break           # daily limit, bad symbol, plan limit...
    vals = j.get("values") or []
    if not vals: print("no more data"); break
    for v in vals:
        rows[v["datetime"]] = {k: v[k] for k in ("datetime","open","high","low","close")}
    oldest = vals[-1]["datetime"]; page += 1
    print(sym, interval, "page", page, "oldest", oldest, "total", len(rows))
    if oldest <= STOP or len(vals) < 5000: break
    end = (datetime.strptime(oldest, "%Y-%m-%d %H:%M:%S") - timedelta(seconds=1)).strftime("%Y-%m-%d %H:%M:%S")
    if page % 5 == 0: save()
    time.sleep(8)
save(); print("saved", fname, len(rows), "rows")
