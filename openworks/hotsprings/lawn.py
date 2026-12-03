"""HS-13 Landscaping/lawn/pest: route density, revenue per route hour, application record check."""
import math

def cluster_routes(stops: list[dict], k: int, iters=20):
    """Simple k-means on lat/lon to group recurring stops into routes."""
    pts = [(s["lat"], s["lon"]) for s in stops]
    cents = pts[:: max(1, len(pts) // k)][:k]
    for _ in range(iters):
        groups = [[] for _ in cents]
        for i, p in enumerate(pts):
            j = min(range(len(cents)), key=lambda c: (p[0] - cents[c][0]) ** 2 + (p[1] - cents[c][1]) ** 2)
            groups[j].append(i)
        cents = [(sum(pts[i][0] for i in g) / len(g), sum(pts[i][1] for i in g) / len(g)) if g else cents[n]
                 for n, g in enumerate(groups)]
    return [[stops[i]["name"] for i in g] for g in groups]

def revenue_per_route_hour(route_revenue: dict[str, float], route_hours: dict[str, float]):
    return {r: round(route_revenue[r] / route_hours[r], 2) for r in route_revenue if route_hours.get(r)}

REQUIRED = ["date", "applicator_license", "product", "epa_reg_no", "rate", "site", "target_pest"]

def application_record_check(records: list[dict]):
    """Pesticide application records: required fields (confirm with Arkansas State Plant Board)."""
    return [{"index": i, "missing": [f for f in REQUIRED if not r.get(f)]} for i, r in enumerate(records)
            if any(not r.get(f) for f in REQUIRED)]

def hiring_plan(last_year_monthly_hours: dict[int, float], hours_per_worker=160, growth=0.1):
    return {m: math.ceil(h * (1 + growth) / hours_per_worker) for m, h in last_year_monthly_hours.items()}
