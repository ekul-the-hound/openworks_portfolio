"""HS-03 Independent hotel/motel/B&B pickup & group-block manager."""
import math
from datetime import date
from ..platform.calendar import day_index

def pace(on_books: dict[str, int], same_time_last_year: dict[str, int], rooms: int):
    out = []
    for d, n in sorted(on_books.items()):
        ly = same_time_last_year.get(d, 0)
        idx, why = day_index(date.fromisoformat(d))
        occ = n / rooms
        rec = "hold rate"
        if idx >= 1.3 and n < ly:
            rec = "behind last year on a big date - check channels/visibility"
        elif idx >= 1.3 and occ >= 0.6:
            rec = "raise rate floor + 2-night minimum"
        elif occ < 0.3 and idx < 1.0:
            rec = "open discounts / packages"
        out.append({"date": d, "on_books": n, "last_year": ly, "occupancy_pct": round(occ * 100), "demand_index": idx,
                    "drivers": why, "recommendation": rec})
    return out

def housekeeping(departures: int, stayovers: int, min_per_departure=30, min_per_stayover=15, shift_minutes=420):
    minutes = departures * min_per_departure + stayovers * min_per_stayover
    return {"minutes": minutes, "housekeepers": max(1, math.ceil(minutes / shift_minutes))}

def group_block(rooms: int, nights: list[str], rate: float, release_days=21, deposit_pct=0.25):
    first = min(nights)
    return {"rooms": rooms, "nights": nights, "rate": rate, "total": round(rooms * len(nights) * rate, 2),
            "deposit": round(rooms * len(nights) * rate * deposit_pct, 2),
            "release_date": date.fromordinal(date.fromisoformat(first).toordinal() - release_days).isoformat(),
            "status": "draft - owner approves before sending"}
