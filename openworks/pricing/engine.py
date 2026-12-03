"""Workflow 12 - Competitor price/menu benchmarking."""
from statistics import median

def price_grid(mine: dict[str, float], competitors: dict[str, dict[str, float]]):
    """mine: {item: price}; competitors: {name: {item: price}} -> position per item."""
    grid = []
    for item, p in mine.items():
        comp = [c[item] for c in competitors.values() if item in c]
        if not comp:
            grid.append({"item": item, "mine": p, "market_median": None, "position": "no comps"})
            continue
        m = median(comp)
        gap = (p - m) / m * 100
        pos = "below market" if gap < -5 else "above market" if gap > 5 else "at market"
        grid.append({"item": item, "mine": p, "market_median": round(m, 2), "low": min(comp),
                     "high": max(comp), "gap_pct": round(gap, 1), "position": pos})
    return grid

def suggestions(grid, unit_cost: dict[str, float], target_margin=0.65, max_move=0.10):
    """Suggest price moves toward market, capped at +/-10%, never below target food/goods margin."""
    out = []
    for g in grid:
        if g["market_median"] is None:
            continue
        cost = unit_cost.get(g["item"])
        floor = cost / (1 - target_margin) if cost else 0
        target = min(max(g["market_median"], floor), g["mine"] * (1 + max_move))
        target = max(target, g["mine"] * (1 - max_move), floor)
        if abs(target - g["mine"]) >= 0.25:
            out.append({"item": g["item"], "from": g["mine"], "to": round(target * 4) / 4,
                        "reason": g["position"] if target >= floor else "margin floor"})
    return out
