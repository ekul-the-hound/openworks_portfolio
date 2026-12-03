"""HS-14 Auto repair/tire: effective labor rate, comeback rate, parts margin, declined-service follow-up."""
from ..platform.compliance import sms_allowed

def effective_labor_rate(labor_sales: float, hours_clocked: float):
    return round(labor_sales / hours_clocked, 2) if hours_clocked else 0

def ro_metrics(orders: list[dict]):
    """orders: {tech, labor_sales, billed_hours, parts_sales, parts_cost, comeback}"""
    by = {}
    for o in orders:
        t = by.setdefault(o["tech"], {"ros": 0, "comebacks": 0, "billed_hours": 0, "labor_sales": 0})
        t["ros"] += 1; t["comebacks"] += bool(o.get("comeback"))
        t["billed_hours"] += o["billed_hours"]; t["labor_sales"] += o["labor_sales"]
    for t in by.values():
        t["comeback_pct"] = round(t["comebacks"] / t["ros"] * 100, 1)
    ps, pc = sum(o["parts_sales"] for o in orders), sum(o["parts_cost"] for o in orders)
    return {"by_tech": by, "parts_margin_pct": round((ps - pc) / ps * 100, 1) if ps else 0}

def declined_followups(declined: list[dict], contacts: list[dict], hour: int, min_value=100):
    ok = {c["name"] for c in sms_allowed(contacts, hour)}
    return [d for d in declined if d["customer"] in ok and d["value"] >= min_value]
