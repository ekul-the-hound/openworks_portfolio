"""Workflow 08 - Freight/shipping overcharge audit."""

def audit(shipments, rate_card, residential_fee=0.0, tol=0.01):
    """shipments: {tracking, zone, weight_lb, billed, service, residential(bool)}.
    rate_card: {service: {zone: [(max_lb, price), ...]}}. Returns overcharges."""
    out = []
    for s in shipments:
        tiers = rate_card.get(s["service"], {}).get(str(s["zone"]))
        if not tiers:
            out.append({**s, "expected": None, "overcharge": None, "issue": "no contracted rate"})
            continue
        w = float(s["weight_lb"])
        expected = next((p for mx, p in sorted(tiers) if w <= mx), sorted(tiers)[-1][1])
        if s.get("residential"):
            expected += residential_fee
        over = round(float(s["billed"]) - expected, 2)
        if over > tol:
            out.append({**s, "expected": round(expected, 2), "overcharge": over, "issue": "billed above contract"})
    return out

def duplicate_tracking(shipments):
    seen, dups = set(), []
    for s in shipments:
        if s["tracking"] in seen:
            dups.append(s)
        seen.add(s["tracking"])
    return dups

def claim_summary(overcharges):
    total = sum(o["overcharge"] or 0 for o in overcharges)
    return {"claims": len(overcharges), "total_recoverable": round(total, 2)}
