"""HS-09 Salon/barber: rebook intervals, empty-chair prediction, consent-gated fill offers, commission check."""
from statistics import median
from datetime import date, timedelta
from ..platform.compliance import sms_allowed

def rebook_interval(visits_by_client: dict[str, list[str]]):
    gaps = []
    for vs in visits_by_client.values():
        ds = sorted(date.fromisoformat(v) for v in vs)
        gaps += [(b - a).days for a, b in zip(ds, ds[1:])]
    return median(gaps) if gaps else None

def overdue_clients(visits_by_client: dict[str, list[str]], today: str, interval: float, grace=1.25):
    t = date.fromisoformat(today)
    return [c for c, vs in visits_by_client.items() if (t - max(date.fromisoformat(v) for v in vs)).days > interval * grace]

def empty_chair_hours(capacity_hours: dict[str, float], booked_hours: dict[str, float]):
    return {s: round(capacity_hours[s] - booked_hours.get(s, 0), 1) for s in capacity_hours}

def fill_offer_list(overdue: list[str], contacts: list[dict], hour: int):
    ok = {c["name"] for c in sms_allowed(contacts, hour)}
    return [c for c in overdue if c in ok]

def commission_check(services: list[dict], rate: float, paid: float, tol=1.0):
    owed = round(sum(s["price"] for s in services) * rate, 2)
    return {"owed": owed, "paid": paid, "difference": round(paid - owed, 2), "ok": abs(paid - owed) <= tol}
