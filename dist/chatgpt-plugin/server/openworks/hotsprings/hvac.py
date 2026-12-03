"""HS-11 HVAC/plumbing: weather-driven call forecast, agreement renewals, capacity vs ad spend."""

def call_forecast(base_calls_per_day: float, forecast_highs: list[float], forecast_lows: list[float]):
    out = []
    for hi, lo in zip(forecast_highs, forecast_lows):
        m = 1.0
        if hi >= 95: m += 0.5 + (hi - 95) * 0.05
        elif hi >= 90: m += 0.25
        if lo <= 20: m += 0.6
        elif lo <= 32: m += 0.3
        out.append(round(base_calls_per_day * m, 1))
    return out

def capacity_alert(forecast_calls: list[float], techs: int, calls_per_tech=4):
    cap = techs * calls_per_tech
    over = [i for i, c in enumerate(forecast_calls) if c > cap]
    under = [i for i, c in enumerate(forecast_calls) if c < 0.6 * cap]
    return {"capacity_per_day": cap, "over_days": over, "slow_days": under,
            "ad_advice": "pause lead ads on over-capacity days" if over else
                         "push maintenance-agreement offers on slow days" if under else "hold"}

def renewal_targets(customers: list[dict], top=10):
    """Rank customers without an agreement by past spend and equipment age."""
    cand = [c for c in customers if not c.get("has_agreement")]
    for c in cand:
        c["score"] = round(c.get("spend_24mo", 0) / 100 + max(0, c.get("equipment_age", 0) - 8) * 3, 1)
    return sorted(cand, key=lambda c: -c["score"])[:top]

def margin_check(price: float, parts: float, labor_hours: float, labor_cost=45, target=0.5):
    m = (price - parts - labor_hours * labor_cost) / price if price else 0
    return {"margin_pct": round(m * 100, 1), "ok": m >= target,
            "min_price": round((parts + labor_hours * labor_cost) / (1 - target), 2)}
