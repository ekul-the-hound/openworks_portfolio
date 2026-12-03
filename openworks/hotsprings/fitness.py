"""HS-20 Boutique fitness/gym: churn early warning, class fill optimization."""
from ..platform.compliance import sms_allowed

def churn_risk(member: dict):
    """member: {name, visits_last_4w, visits_prior_4w, failed_payments, tenure_months}"""
    r = 0.1
    prior = member.get("visits_prior_4w", 0)
    if prior:
        drop = 1 - member.get("visits_last_4w", 0) / prior
        r += max(0, drop) * 0.5
    if member.get("visits_last_4w", 0) == 0: r += 0.25
    r += 0.2 * min(2, member.get("failed_payments", 0))
    if member.get("tenure_months", 0) < 3: r += 0.1
    return round(min(r, 0.99), 2)

def at_risk(members: list[dict], contacts: list[dict], hour: int, threshold=0.5):
    ok = {c["name"] for c in sms_allowed(contacts, hour)}
    out = [dict(m, risk=churn_risk(m), can_text=m["name"] in ok) for m in members]
    return sorted([m for m in out if m["risk"] >= threshold], key=lambda m: -m["risk"])

def class_fill(classes: list[dict], low=40, high=90):
    """classes: {name, capacity, avg_attendance}"""
    out = []
    for c in classes:
        f = c["avg_attendance"] / c["capacity"] * 100
        out.append({"class": c["name"], "fill_pct": round(f, 1),
                    "action": "add a session" if f >= high else "move/merge" if f < low else "keep"})
    return out

def monthly_churn(start_members: int, cancels: int):
    return round(cancels / start_members * 100, 1) if start_members else 0
