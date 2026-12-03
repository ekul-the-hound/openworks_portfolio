"""HS-12 Roofing/remodel/GC: job-cost variance, change orders, lien & draw tracker, storm outreach list."""
from datetime import date, timedelta
from ..platform.compliance import sms_allowed

def job_variance(estimate: dict[str, float], actual: dict[str, float]):
    rows = []
    for k in sorted(set(estimate) | set(actual)):
        e, a = estimate.get(k, 0), actual.get(k, 0)
        rows.append({"category": k, "estimate": e, "actual": a, "variance": round(a - e, 2),
                     "pct": round((a - e) / e * 100, 1) if e else None})
    te, ta = sum(estimate.values()), sum(actual.values())
    return {"rows": rows, "total_variance": round(ta - te, 2), "over_budget": ta > te}

def change_order(job: str, description: str, materials: float, hours: float, rate: float, markup=0.2):
    sub = materials + hours * rate
    return {"job": job, "description": description, "materials": materials, "labor": round(hours * rate, 2),
            "total": round(sub * (1 + markup), 2), "status": "draft - customer signs before work starts"}

def lien_tracker(last_work_dates: dict[str, str], notice_days: int, today: str):
    """notice_days: your state's lien-notice window (verify Arkansas law/your attorney)."""
    t = date.fromisoformat(today)
    out = []
    for job, d in last_work_dates.items():
        due = date.fromisoformat(d) + timedelta(days=notice_days)
        out.append({"job": job, "deadline": due.isoformat(), "days_left": (due - t).days})
    return sorted(out, key=lambda r: r["days_left"])

def storm_outreach(customers: list[dict], affected_zips: set[str], hour: int):
    in_zone = [c for c in customers if c["zip"] in affected_zips]
    return sms_allowed(in_zone, hour)
