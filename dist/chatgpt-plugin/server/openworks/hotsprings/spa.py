"""HS-08 Bathhouse/spa/massage: yield by treatment hour, gift-card liability, therapist caps."""
from datetime import date
from ..platform.calendar import day_index

def revpath(revenue: float, rooms: int, open_hours: float):
    """Revenue per available treatment-room hour."""
    return round(revenue / (rooms * open_hours), 2) if rooms and open_hours else 0

def yield_plan(dates: list[str], base_price: dict[str, float], max_up=0.15, max_down=0.15):
    out = []
    for d in dates:
        idx, why = day_index(date.fromisoformat(d))
        m = 1 + max(-max_down, min(max_up, (idx - 1) * 0.3))
        out.append({"date": d, "index": idx, "drivers": why,
                    "prices": {s: round(p * m / 5) * 5 for s, p in base_price.items()},
                    "offer_locals_package": idx < 0.9})
    return out

def gift_card_liability(sold: list[dict], redeemed: list[dict], breakage_after_days=None):
    out = sum(c["amount"] for c in sold) - sum(r["amount"] for r in redeemed)
    return {"outstanding": round(out, 2), "note": "Record as a liability (deferred revenue) in QuickBooks until redeemed."}

def therapist_schedule(bookings_per_day: int, therapists: list[str], max_sessions=6):
    cap = len(therapists) * max_sessions
    return {"capacity": cap, "over_capacity": max(0, bookings_per_day - cap),
            "per_therapist": {t: min(max_sessions, -(-bookings_per_day // len(therapists))) for t in therapists}}
