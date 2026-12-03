"""Workflow 11 - Daily cash reconciliation (POS vs. deposits), multi-location."""
from datetime import date, timedelta

def reconcile(pos_days: list[dict], deposits: list[dict], tol=5.00, lag_days=3):
    """pos_days: {location, date, cash, card}. deposits: {location, date, amount, type: cash|card}.
    Card batches usually land 1-3 days later; cash deposits within lag_days."""
    used, rows = set(), []
    for d in pos_days:
        for typ in ("cash", "card"):
            expected = float(d[typ])
            if not expected:
                continue
            day = date.fromisoformat(d["date"])
            match = None
            for i, dep in enumerate(deposits):
                if i in used or dep["location"] != d["location"] or dep["type"] != typ:
                    continue
                gap = (date.fromisoformat(dep["date"]) - day).days
                if 0 <= gap <= lag_days and abs(float(dep["amount"]) - expected) <= max(tol, 0.05 * expected):
                    match = i
                    break
            if match is None:
                rows.append({"location": d["location"], "date": d["date"], "type": typ,
                             "expected": expected, "deposited": 0.0, "variance": -expected,
                             "status": "missing deposit"})
            else:
                used.add(match)
                var = round(float(deposits[match]["amount"]) - expected, 2)
                rows.append({"location": d["location"], "date": d["date"], "type": typ,
                             "expected": expected, "deposited": float(deposits[match]["amount"]),
                             "variance": var, "status": "ok" if abs(var) <= tol else "variance"})
    unmatched = [dep for i, dep in enumerate(deposits) if i not in used]
    return rows, unmatched

def summary(rows):
    by = {}
    for r in rows:
        s = by.setdefault(r["location"], {"days": 0, "issues": 0, "net_variance": 0.0})
        s["days"] += 1
        s["issues"] += r["status"] != "ok"
        s["net_variance"] = round(s["net_variance"] + r["variance"], 2)
    return by
