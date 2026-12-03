"""HS-02 Short-term rental revenue & compliance copilot (audits the PMS, doesn't replace it)."""
from datetime import date, timedelta
from ..platform.calendar import day_index
from ..platform.compliance import fair_housing_lint

def pricing_gaps(my_rates: dict[str, float], comp_median: dict[str, float], booked: set[str], threshold=0.9):
    """Unbooked high-demand nights priced well under comps -> raise; very low-demand -> consider discount."""
    out = []
    for d, rate in sorted(my_rates.items()):
        if d in booked:
            continue
        idx, why = day_index(date.fromisoformat(d))
        comp = comp_median.get(d)
        if comp and idx >= 1.3 and rate < threshold * comp:
            out.append({"date": d, "rate": rate, "comp": comp, "suggest": round(min(comp, rate * 1.25), 0),
                        "why": why, "action": "raise"})
        elif idx <= 0.85 and comp and rate > comp:
            out.append({"date": d, "rate": rate, "comp": comp, "suggest": round(max(comp, rate * 0.85), 0),
                        "why": why, "action": "lower"})
    return out

def orphan_nights(booked: list[str], start: str, end: str, min_stay=2):
    """Unbooked gaps shorter than min stay - candidates for a 1-night exception or discount."""
    s, e = date.fromisoformat(start), date.fromisoformat(end)
    b = {date.fromisoformat(x) for x in booked}
    out, run = [], []
    d = s
    while d <= e:
        if d in b:
            if run and len(run) < min_stay and (run[0] - timedelta(days=1)) in b:
                out += [x.isoformat() for x in run]
            run = []
        else:
            run.append(d)
        d += timedelta(days=1)
    return out

def owner_statement(payouts: list[dict], deposits: list[dict], mgmt_fee_pct: float, cleaning: float, tol=1.0):
    """Ties PMS payouts to bank deposits (QuickBooks) and computes owner net."""
    dep_amounts = [round(float(d["amount"]), 2) for d in deposits]
    unmatched = []
    for p in payouts:
        a = round(float(p["amount"]), 2)
        hit = next((x for x in dep_amounts if abs(x - a) <= tol), None)
        if hit is None:
            unmatched.append(p)
        else:
            dep_amounts.remove(hit)
    gross = sum(float(p["amount"]) for p in payouts)
    fee = round(gross * mgmt_fee_pct, 2)
    return {"gross": round(gross, 2), "management_fee": fee, "cleaning": cleaning,
            "owner_net": round(gross - fee - cleaning, 2), "unmatched_payouts": unmatched, "ready": not unmatched}

def license_fee(max_occupancy: int):
    """Hot Springs STR business license: $50 per person of max occupancy, $200 minimum (verify current ordinance)."""
    return max(200, 50 * max_occupancy)

def compliance_due(license_expires: str, today: str, warn_days=45):
    left = (date.fromisoformat(license_expires) - date.fromisoformat(today)).days
    return {"days_left": left, "renew_now": left <= warn_days}

def listing_lint(text: str):
    return fair_housing_lint(text)
