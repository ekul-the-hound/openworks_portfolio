"""HS-10 Real estate / property management: deadline tracker, DOM vs market, Fair Housing guard, delinquency."""
from datetime import date, timedelta
from statistics import median
from ..platform.compliance import fair_housing_lint

def deadlines(contract_date: str, terms: dict[str, int], today: str, warn=3):
    c, t = date.fromisoformat(contract_date), date.fromisoformat(today)
    out = []
    for name, days in sorted(terms.items(), key=lambda kv: kv[1]):
        due = c + timedelta(days=days)
        left = (due - t).days
        out.append({"item": name, "due": due.isoformat(), "days_left": left,
                    "status": "overdue" if left < 0 else "due soon" if left <= warn else "ok"})
    return out

def dom_vs_market(my_dom: dict[str, int], market_dom: list[int]):
    m = median(market_dom)
    return {"market_median": m, "listings": {k: {"dom": v, "vs_market": v - m, "review_price": v > 1.5 * m}
                                             for k, v in my_dom.items()}}

def listing_check(text: str):
    return fair_housing_lint(text)

def delinquency(rent_roll: list[dict]):
    late = [r for r in rent_roll if r["balance"] > 0]
    return {"units_late": len(late), "total_late": round(sum(r["balance"] for r in late), 2),
            "list": sorted(late, key=lambda r: -r["balance"])}
