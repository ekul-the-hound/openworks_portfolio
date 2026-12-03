"""Workflow 10 - Inventory dashboard + low-stock reorder list."""
import math
from statistics import mean, pstdev

def reorder_point(daily_sales: list[float], lead_days: int, service_z=1.65):
    """Demand during lead time + safety stock (z * sd * sqrt(lead))."""
    d = mean(daily_sales)
    sd = pstdev(daily_sales) if len(daily_sales) > 1 else 0
    return math.ceil(d * lead_days + service_z * sd * math.sqrt(lead_days))

def reorder_list(items: list[dict]):
    """items: {sku, name, on_hand, daily_sales:[...], lead_days, case_qty}."""
    out = []
    for it in items:
        rop = reorder_point(it["daily_sales"], it["lead_days"])
        if it["on_hand"] <= rop:
            need = rop * 2 - it["on_hand"]            # bring back to ~2x reorder point
            case = it.get("case_qty", 1)
            qty = math.ceil(need / case) * case
            days_left = it["on_hand"] / max(mean(it["daily_sales"]), 1e-9)
            out.append({"sku": it["sku"], "name": it["name"], "on_hand": it["on_hand"],
                        "reorder_point": rop, "order_qty": qty, "days_of_stock": round(days_left, 1)})
    return sorted(out, key=lambda r: r["days_of_stock"])

def dead_stock(items, days_without_sale=60):
    return [i["sku"] for i in items if i.get("days_since_last_sale", 0) >= days_without_sale]

def turns(cogs_annual, avg_inventory_value):
    return round(cogs_annual / avg_inventory_value, 2) if avg_inventory_value else 0.0
