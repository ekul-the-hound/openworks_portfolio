"""Hot Springs demand calendar: one shared, event-aware demand index every workflow can use.

Index 1.0 = an ordinary day. Built from:
  * Oaklawn racing 2026-27 (verified from Oaklawn announcements)
  * lake season (Memorial Day - Labor Day), US holidays, the Jan-Feb lull
  * optional local events CSV (date,name,multiplier) maintained by the owner/partner
  * optional owner history: multiply by the business's own day-of-week pattern
"""
import csv
from datetime import date, timedelta
from pathlib import Path

OAKLAWN = {
    "holiday_meet": (date(2026, 11, 27), date(2027, 1, 10)),
    "classic_meet": (date(2027, 1, 22), date(2027, 5, 1)),
}
OAKLAWN_RACE_DOW = {3, 4, 5, 6}          # Thu-Sun typical race days
OAKLAWN_EXTRA_DAYS = {date(2027, 2, 15), date(2027, 4, 29)}
STAKES = {
    date(2027, 3, 13): ("Rebel Stakes", 1.35),
    date(2027, 3, 27): ("Fantasy Stakes", 1.25),
    date(2027, 4, 10): ("Arkansas Derby", 1.9),
    date(2027, 4, 17): ("Apple Blossom / Oaklawn Handicap", 1.4),
}

def _memorial_day(y):
    d = date(y, 5, 31)
    while d.weekday() != 0:
        d -= timedelta(days=1)
    return d

def _labor_day(y):
    d = date(y, 9, 1)
    while d.weekday() != 0:
        d += timedelta(days=1)
    return d

HOLIDAYS = {(7, 4): ("Independence Day", 1.4), (12, 25): ("Christmas", 0.6), (1, 1): ("New Year's Day", 0.9),
            (12, 31): ("New Year's Eve", 1.3), (2, 14): ("Valentine's Day", 1.2), (3, 17): ("St. Patrick's Day", 1.3)}

def load_events(path: str | Path | None):
    events = {}
    if path and Path(path).exists():
        with open(path, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                events[date.fromisoformat(r["date"])] = (r["name"], float(r["multiplier"]))
    return events

def day_index(d: date, events: dict | None = None):
    idx, why = 1.0, []
    if d.weekday() in (4, 5):
        idx *= 1.25; why.append("weekend")
    for meet, (a, b) in OAKLAWN.items():
        if a <= d <= b and (d.weekday() in OAKLAWN_RACE_DOW or d in OAKLAWN_EXTRA_DAYS):
            idx *= 1.15; why.append(f"Oaklawn race day ({meet.replace('_', ' ')})")
    if d in STAKES:
        name, m = STAKES[d]; idx *= m; why.append(name)
    if _memorial_day(d.year) <= d <= _labor_day(d.year):
        idx *= 1.2; why.append("lake season")
    if d.month in (1, 2) and d not in STAKES:
        idx *= 0.8; why.append("Jan-Feb lull")
    if (d.month, d.day) in HOLIDAYS:
        name, m = HOLIDAYS[(d.month, d.day)]; idx *= m; why.append(name)
    if events and d in events:
        name, m = events[d]; idx *= m; why.append(name)
    return round(idx, 2), why

def demand_calendar(start: date, days=90, events_csv=None):
    ev = load_events(events_csv)
    out = []
    for i in range(days):
        d = start + timedelta(days=i)
        idx, why = day_index(d, ev)
        out.append({"date": d.isoformat(), "index": idx, "drivers": why})
    return out

def peaks(cal, top=10):
    return sorted(cal, key=lambda r: -r["index"])[:top]

def forecast_from_history(base_by_dow: dict[int, float], start: date, days=14, events_csv=None):
    """Owner's own average by weekday (0=Mon) x local demand index."""
    ev = load_events(events_csv)
    return [{"date": (start + timedelta(days=i)).isoformat(),
             "forecast": round(base_by_dow.get((start + timedelta(days=i)).weekday(), 0) *
                               day_index(start + timedelta(days=i), ev)[0], 1)} for i in range(days)]
