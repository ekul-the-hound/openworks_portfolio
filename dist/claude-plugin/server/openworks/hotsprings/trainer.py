"""HS-21 Gym owners & personal trainers: packages/renewals, trainer payouts & utilization,
client adherence, program progression and the lead -> trial -> member funnel.

Fitness coaching data only. Not medical advice: anything about injuries, pain or health
conditions is referred to the client's doctor/physical therapist, never programmed around by AI.
"""
from datetime import date

def package_status(packages: list[dict], today: str, low_sessions=2, expiring_days=14):
    """packages: {client, trainer, sessions_bought, sessions_used, expires, price}.
    Flags clients to renew (few sessions left or expiring soon) and sessions about to be forfeited."""
    t = date.fromisoformat(today)
    out = []
    for p in packages:
        left = p["sessions_bought"] - p["sessions_used"]
        days = (date.fromisoformat(p["expires"]) - t).days
        status = "ok"
        if left <= 0:
            status = "renew now (used up)"
        elif left <= low_sessions:
            status = "renew soon"
        if 0 <= days <= expiring_days and left > 0:
            status = f"expiring in {days} days with {left} sessions left - book them"
        elif days < 0 and left > 0:
            status = "expired with unused sessions - check your policy"
        out.append({"client": p["client"], "trainer": p["trainer"], "sessions_left": left,
                    "days_to_expiry": days, "per_session": round(p["price"] / p["sessions_bought"], 2),
                    "status": status})
    return sorted(out, key=lambda r: (r["status"] == "ok", r["sessions_left"]))

def deferred_revenue(packages: list[dict]):
    """Prepaid sessions not yet delivered = a liability until used (book it that way in QuickBooks)."""
    return round(sum(max(0, p["sessions_bought"] - p["sessions_used"]) * p["price"] / p["sessions_bought"]
                     for p in packages), 2)

def trainer_payouts(sessions: list[dict], comp: dict[str, dict], available_hours: dict[str, float]):
    """sessions: {trainer, client, hours, price}. comp: {trainer: {type: 'per_session'|'split', rate}}.
    Returns pay, gym share and utilization per trainer."""
    out = {}
    for s in sessions:
        t = out.setdefault(s["trainer"], {"sessions": 0, "hours": 0.0, "revenue": 0.0, "pay": 0.0})
        c = comp[s["trainer"]]
        t["sessions"] += 1
        t["hours"] += s["hours"]
        t["revenue"] += s["price"]
        t["pay"] += c["rate"] if c["type"] == "per_session" else s["price"] * c["rate"]
    for name, t in out.items():
        t["pay"] = round(t["pay"], 2)
        t["gym_share"] = round(t["revenue"] - t["pay"], 2)
        av = available_hours.get(name)
        t["utilization_pct"] = round(t["hours"] / av * 100, 1) if av else None
    return out

def adherence(clients: list[dict], threshold=0.7):
    """clients: {client, scheduled_4w, attended_4w}. Flags clients slipping below 70% attendance."""
    out = []
    for c in clients:
        rate = c["attended_4w"] / c["scheduled_4w"] if c["scheduled_4w"] else 0
        out.append({"client": c["client"], "attendance_pct": round(rate * 100), "check_in": rate < threshold})
    return sorted(out, key=lambda r: r["attendance_pct"])

def progression(log: list[dict], upper_step=0.05, lower_step=0.025):
    """Double-progression suggestion per exercise. log: {client, exercise, weight, target_reps:[lo,hi], reps:[...]}.
    If every set hit the top of the rep range -> add load; if any set missed the bottom -> hold/reduce.
    Suggestions only: the trainer decides, and any pain/injury report stops progression."""
    out = []
    for e in log:
        lo, hi = e["target_reps"]
        if e.get("pain_reported"):
            sug, w = "stop - refer to doctor/PT before progressing", e["weight"]
        elif all(r >= hi for r in e["reps"]):
            step = upper_step if e.get("upper_body") else lower_step * 2
            w = round(e["weight"] * (1 + step) / 2.5) * 2.5
            sug = "add load"
        elif any(r < lo for r in e["reps"]):
            sug, w = "hold or reduce load", e["weight"]
        else:
            sug, w = "same load, add reps", e["weight"]
        out.append({"client": e["client"], "exercise": e["exercise"], "now": e["weight"], "next": w, "suggestion": sug})
    return out

def trial_funnel(leads: list[dict]):
    """leads: {source, booked_trial(bool), showed(bool), joined(bool)} -> conversion by source."""
    by = {}
    for l in leads:
        s = by.setdefault(l["source"], {"leads": 0, "trials": 0, "showed": 0, "joined": 0})
        s["leads"] += 1
        s["trials"] += bool(l.get("booked_trial"))
        s["showed"] += bool(l.get("showed"))
        s["joined"] += bool(l.get("joined"))
    for s in by.values():
        s["lead_to_member_pct"] = round(s["joined"] / s["leads"] * 100, 1) if s["leads"] else 0
        s["trial_close_pct"] = round(s["joined"] / s["showed"] * 100, 1) if s["showed"] else 0
    return dict(sorted(by.items(), key=lambda kv: -kv[1]["lead_to_member_pct"]))
