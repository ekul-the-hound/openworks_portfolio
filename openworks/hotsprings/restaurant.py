"""HS-01 Restaurant prime-cost forecaster: covers forecast x demand calendar -> prep pars, labor, prime cost."""
import math
from datetime import date
from ..platform.calendar import forecast_from_history

def covers_forecast(avg_covers_by_dow: dict[int, float], start: date, days=14, events_csv=None):
    return forecast_from_history(avg_covers_by_dow, start, days, events_csv)

def prep_pars(forecast: list[dict], usage_per_cover: dict[str, float], on_hand: dict[str, float], buffer=0.1):
    """Ingredient needs for the forecast window minus what's on hand -> order draft."""
    total = sum(f["forecast"] for f in forecast)
    out = {}
    for item, per in usage_per_cover.items():
        need = math.ceil(total * per * (1 + buffer) - on_hand.get(item, 0))
        if need > 0:
            out[item] = need
    return out

def labor_plan(forecast: list[dict], avg_check: float, target_labor_pct: float, wage: float, min_hours=16):
    return [{"date": f["date"], "sales": round(f["forecast"] * avg_check, 2),
             "labor_hours": max(min_hours, round(f["forecast"] * avg_check * target_labor_pct / wage, 1))}
            for f in forecast]

def prime_cost(sales: float, cogs: float, labor: float):
    return {"prime_cost_pct": round((cogs + labor) / sales * 100, 1) if sales else 0.0,
            "food_cost_pct": round(cogs / sales * 100, 1) if sales else 0.0,
            "labor_pct": round(labor / sales * 100, 1) if sales else 0.0}

def mape(forecast: list[float], actual: list[float]):
    pairs = [(f, a) for f, a in zip(forecast, actual) if a]
    return round(sum(abs(f - a) / a for f, a in pairs) / len(pairs) * 100, 1) if pairs else None
