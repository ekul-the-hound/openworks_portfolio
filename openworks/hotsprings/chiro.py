"""HS-07 Chiropractic/PT/wellness: care-plan adherence & capacity (de-identified)."""

def plan_completion(plans: list[dict]):
    """plans: {visits_prescribed, visits_done, status}"""
    done = [p for p in plans if p["visits_done"] >= p["visits_prescribed"]]
    dropped = [p for p in plans if p["status"] == "inactive" and p["visits_done"] < p["visits_prescribed"]]
    avg_drop = (sum(p["visits_done"] for p in dropped) / len(dropped)) if dropped else None
    return {"completion_pct": round(len(done) / len(plans) * 100, 1), "dropouts": len(dropped),
            "avg_visit_at_dropout": round(avg_drop, 1) if avg_drop else None}

def utilization(booked_hours: float, available_hours: float):
    return round(booked_hours / available_hours * 100, 1) if available_hours else 0

def template_change(hour_fill: dict[int, float], low=50, high=90):
    return {"open_more": [h for h, f in hour_fill.items() if f >= high],
            "consolidate": [h for h, f in hour_fill.items() if f < low]}
