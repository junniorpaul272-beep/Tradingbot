"""Japanese holidays + the 'settlement day' rule used in the backtest.

The rule that was backtested (USDJPY, 2010-2026, 1,202 trades):
  trade day = a weekday whose day-of-month is 5, 10, 15, 20, 25 or 30,
              OR a Friday when the Saturday/Sunday right after it has such a day-of-month.
Japanese holidays were NOT part of that backtest, so this module only FLAGS them.
"""
from datetime import date, timedelta

SETTLEMENT_DAYS = (5, 10, 15, 20, 25, 30)
WEEKDAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]


def _nth_weekday(y, m, weekday, n):
    d = date(y, m, 1)
    d += timedelta(days=(weekday - d.weekday()) % 7)
    return d + timedelta(weeks=n - 1)


def _equinox(y, vernal):
    base = 20.8431 if vernal else 23.2488          # standard approximation, valid 1980-2099
    return date(y, 3 if vernal else 9, int(base + 0.242194 * (y - 1980) - int((y - 1980) / 4)))


_cache = {}


def national_holidays(y):
    """{date: name} for Japanese national holidays in year y (incl. substitute + 'citizens' holidays)."""
    if y in _cache:
        return _cache[y]
    h = {date(y, 1, 1): "New Year's Day", _nth_weekday(y, 1, 0, 2): "Coming of Age Day",
         date(y, 2, 11): "National Foundation Day", _equinox(y, True): "Vernal Equinox Day",
         date(y, 4, 29): "Showa Day", date(y, 5, 3): "Constitution Memorial Day",
         date(y, 5, 4): "Greenery Day", date(y, 5, 5): "Children's Day",
         _nth_weekday(y, 9, 0, 3): "Respect for the Aged Day", _equinox(y, False): "Autumnal Equinox Day",
         date(y, 11, 3): "Culture Day", date(y, 11, 23): "Labor Thanksgiving Day"}
    if y >= 2020: h[date(y, 2, 23)] = "Emperor's Birthday"
    elif y >= 1989: h[date(y, 12, 23)] = "Emperor's Birthday"
    # Marine Day / Mountain Day / Sports Day (with the Olympic-year moves of 2020 and 2021)
    h[{2020: date(2020, 7, 23), 2021: date(2021, 7, 22)}.get(y, _nth_weekday(y, 7, 0, 3))] = "Marine Day"
    if y >= 2016: h[{2020: date(2020, 8, 10), 2021: date(2021, 8, 9)}.get(y, date(y, 8, 11))] = "Mountain Day"
    h[{2020: date(2020, 7, 24), 2021: date(2021, 7, 23)}.get(y, _nth_weekday(y, 10, 0, 2))] = "Sports Day"
    if y == 2019: h[date(2019, 5, 1)] = "Emperor's Accession"; h[date(2019, 10, 22)] = "Enthronement Ceremony"
    # substitute holidays (holiday on a Sunday -> next day that is not already a holiday)
    for d in sorted(list(h)):
        if d.weekday() == 6:
            s = d + timedelta(days=1)
            while s in h: s += timedelta(days=1)
            h[s] = "Substitute Holiday"
    # a single day sandwiched between two holidays is also a holiday
    for d in sorted(list(h)):
        m = d + timedelta(days=1)
        if m not in h and (d + timedelta(days=2)) in h and m.weekday() != 6:
            h[m] = "Citizens' Holiday"
    _cache[y] = h
    return h


def jp_holiday(d):
    return national_holidays(d.year).get(d)


def bank_holiday(d):
    """Bank of Japan year-end/new-year closure (Dec 31 - Jan 3) that is not a national holiday."""
    if (d.month, d.day) in ((12, 31), (1, 2), (1, 3)): return "Bank holiday (year-end/new-year)"
    return None


def rule_day(d):
    """Return 'gotobi' | 'pre-weekend' | None according to the backtested rule."""
    if d.weekday() >= 5: return None
    if d.day in SETTLEMENT_DAYS: return "gotobi"
    if d.weekday() == 4 and any((d + timedelta(days=k)).day in SETTLEMENT_DAYS for k in (1, 2)): return "pre-weekend"
    return None


def flags(d):
    """List of warning strings for a trade day."""
    f = []
    name = jp_holiday(d) or bank_holiday(d)
    if name: f.append(f"TOKYO HOLIDAY: {name}")
    nxt, prv = d + timedelta(days=1), d - timedelta(days=1)
    if d.weekday() == 4:
        mon = d + timedelta(days=3)
        if jp_holiday(mon): f.append(f"Monday {mon:%b %d} is a holiday ({jp_holiday(mon)}): the real settlement could roll to the next business day instead of today (not tested)")
    if d.weekday() < 4 and (jp_holiday(nxt) or bank_holiday(nxt)):
        f.append(f"next day is a Tokyo holiday ({jp_holiday(nxt) or bank_holiday(nxt)})")
    if d.weekday() > 0 and (jp_holiday(prv) or bank_holiday(prv)):
        f.append(f"previous day was a Tokyo holiday ({jp_holiday(prv) or bank_holiday(prv)})")
    if (d.month, d.day) in ((12, 29), (12, 30)) or (d.month == 1 and d.day in (4, 5)):
        f.append("year-end / new-year period: thin liquidity, wider spreads")
    return f


def upcoming(start, end):
    out, d = [], start
    while d <= end:
        r = rule_day(d)
        if r: out.append((d, r, flags(d)))
        d += timedelta(days=1)
    return out


def holidays_between(start, end):
    out, d = [], start
    while d <= end:
        n = jp_holiday(d) or bank_holiday(d)
        if n: out.append((d, n))
        d += timedelta(days=1)
    return out
