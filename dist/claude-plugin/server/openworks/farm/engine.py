"""Workflow 1 - Farm: market and harvest optimization engine."""
from dataclasses import dataclass
from statistics import mean
from ..platform.stats import interval, linear_fit

@dataclass
class Crop:
    name: str
    price: float          # $/unit
    cost: float           # $/unit to grow + harvest
    weight: float         # lb per unit (truck capacity)
    shelf_days: int       # tomatoes ~ days, squash ~ weeks
    haul_cost: float = 0.05  # $/unit to haul unsold produce home

# ---- Demand forecasting -------------------------------------------------
def forecast(history: list[float], weather_factor=1.0, event_factor=1.0, season_factor=1.0):
    """Range forecast for one crop/market/week, e.g. (40, 47, 55)."""
    lo, mid, hi = interval(history)
    f = weather_factor * event_factor * season_factor
    return round(lo * f, 1), round(mid * f, 1), round(hi * f, 1)

# ---- Load optimization -----------------------------------------------------
def expected_profit(crop: Crop, bring: float, demand: tuple[float, float, float]) -> float:
    lo, mid, hi = demand
    scenarios = [(lo, 0.25), (mid, 0.5), (hi, 0.25)]
    spoil = 1.0 if crop.shelf_days <= 3 else 0.3 if crop.shelf_days <= 10 else 0.05
    ev = 0.0
    for d, p in scenarios:
        sold = min(bring, d)
        left = bring - sold
        ev += p * (sold * crop.price - left * (crop.haul_cost + spoil * crop.cost))
    return ev - bring * 0.0

def optimize_load(crops: list[Crop], demand: dict, on_hand: dict, truck_lb: float, step=5):
    """Greedy marginal-profit fill of the truck."""
    load = {c.name: 0.0 for c in crops}
    used = 0.0
    while True:
        best, gain = None, 0.0
        for c in crops:
            if load[c.name] + step > on_hand.get(c.name, 0) or used + step * c.weight > truck_lb:
                continue
            g = (expected_profit(c, load[c.name] + step, demand[c.name])
                 - expected_profit(c, load[c.name], demand[c.name])) / (step * c.weight)
            if g > gain:
                best, gain = c, g
        if not best:
            return load
        load[best.name] += step
        used += step * best.weight

# ---- Dynamic pricing ---------------------------------------------------------
def elasticity(prices, quantities):
    """Log-log slope = price elasticity of demand from your own history."""
    import math
    s, _ = linear_fit([math.log(p) for p in prices], [math.log(q) for q in quantities])
    return s

def suggest_price(price, qty, elast, unit_cost, grid=(0.8, 0.9, 1.0, 1.1, 1.2)):
    best = max(grid, key=lambda m: (price * m - unit_cost) * qty * m ** elast)
    return round(price * best, 2)

def markdown(price, remaining, expected_remaining_sales, shelf_days, pct=0.2):
    """Mid-market markdown: cut price if you'll otherwise haul a lot home."""
    if shelf_days <= 3 and remaining > 1.3 * expected_remaining_sales:
        return round(price * (1 - pct), 2)
    return price

# ---- Multi-channel allocation ---------------------------------------------------
def allocate(qty, channels: dict[str, dict], shelf_days: int):
    """channels: {name: {'margin':$/unit, 'cap':units, 'min_shelf':days}} -> greedy by margin."""
    out, left = {}, qty
    for name, ch in sorted(channels.items(), key=lambda kv: -kv[1]["margin"]):
        if shelf_days < ch.get("min_shelf", 0):
            continue
        take = min(left, ch["cap"])
        out[name], left = take, left - take
    out["preserve"] = out.get("preserve", 0) + left
    return out

# ---- Planting planner + learning loop ----------------------------------------------
def planting_plan(season: dict[str, dict]):
    """season: {crop: {'profit_per_bed': $, 'sell_through': 0-1}} -> more/same/less."""
    avg = mean(v["profit_per_bed"] for v in season.values())
    plan = {}
    for crop, v in season.items():
        if v["profit_per_bed"] > 1.2 * avg and v["sell_through"] > 0.85:
            plan[crop] = "plant more"
        elif v["profit_per_bed"] < 0.7 * avg or v["sell_through"] < 0.5:
            plan[crop] = "plant less"
        else:
            plan[crop] = "keep"
    return plan

def forecast_error(forecasts, actuals):
    """Mean absolute % error after each market; feeds retraining."""
    return round(mean(abs(f - a) / a for f, a in zip(forecasts, actuals) if a), 3)

def weekly_text(load: dict, prices: dict) -> str:
    lines = [f"{c}: bring {q:.0f} @ ${prices.get(c, 0):.2f}" for c, q in load.items() if q]
    return "This week's plan:\n" + "\n".join(lines) + "\nReply after market: what came home?"


def sunday_plan(crops: list[Crop], sales_history: dict, on_hand: dict, truck_lb: float):
    """The one weekly output an owner needs: pick list, truck load and price card."""
    demand = {c.name: forecast(sales_history[c.name]) for c in crops}
    load = optimize_load(crops, demand, on_hand, truck_lb)
    return {"pick_list": {k: v for k, v in load.items() if v},
            "forecast": {k: {"low": d[0], "likely": d[1], "high": d[2]} for k, d in demand.items()},
            "price_card": {c.name: c.price for c in crops if load.get(c.name)},
            "text": weekly_text(load, {c.name: c.price for c in crops})}

def sell_through(brought: float, sold: float):
    return round(sold / brought * 100, 1) if brought else 0.0
