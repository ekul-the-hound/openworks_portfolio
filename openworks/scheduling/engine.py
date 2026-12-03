"""Workflow 16 - Sales-vs-labor scheduling assistant (read-only recommendations)."""
import math

def staff_needed(forecast_sales_by_hour: dict[int, float], sales_per_labor_hour=75.0, minimum=2):
    return {h: max(minimum, math.ceil(s / sales_per_labor_hour)) for h, s in forecast_sales_by_hour.items()}

def labor_pct(hours: float, wage: float, sales: float):
    return round(hours * wage / sales * 100, 1) if sales else 0.0

def compare(scheduled: dict[int, int], needed: dict[int, int]):
    """Hours where the current schedule is over/under the recommendation."""
    out = []
    for h in sorted(needed):
        diff = scheduled.get(h, 0) - needed[h]
        if diff:
            out.append({"hour": h, "scheduled": scheduled.get(h, 0), "recommended": needed[h],
                        "change": diff, "note": "overstaffed" if diff > 0 else "understaffed"})
    return out

def hours_saved(scheduled: dict[int, int], needed: dict[int, int]):
    return sum(max(0, scheduled.get(h, 0) - n) for h, n in needed.items())
