"""HS-04 Bars/breweries/distilleries: pour-cost variance, event orders, alcohol-ad lint."""
import math
from ..platform.compliance import alcohol_ad_lint

def pour_variance(items: list[dict], tolerance_pct=3.0):
    """items: {sku, sold_units, oz_per_unit, start_oz, received_oz, end_oz}. Expected vs actual usage."""
    out = []
    for i in items:
        expected = i["sold_units"] * i["oz_per_unit"]
        actual = i["start_oz"] + i["received_oz"] - i["end_oz"]
        var = (actual - expected) / expected * 100 if expected else 0
        out.append({"sku": i["sku"], "expected_oz": round(expected, 1), "actual_oz": round(actual, 1),
                    "variance_pct": round(var, 1), "flag": var > tolerance_pct})
    return sorted(out, key=lambda r: -r["variance_pct"])

def pour_cost(cost_of_product: float, sales: float):
    return round(cost_of_product / sales * 100, 1) if sales else 0.0

def event_order(base_units_per_day: dict[str, float], demand_index: float, on_hand: dict[str, float], case: dict[str, int]):
    out = {}
    for sku, base in base_units_per_day.items():
        need = base * demand_index - on_hand.get(sku, 0)
        if need > 0:
            c = case.get(sku, 1)
            out[sku] = math.ceil(need / c) * c
    return out

def promo_lint(text: str):
    return alcohol_ad_lint(text)
