"""Workflow 09 - Vendor price monitor + reorder recommender."""

def price_changes(previous: dict, current: dict, threshold=0.03):
    """{(vendor, sku): price} -> changes above threshold."""
    out = []
    for k, p in current.items():
        old = previous.get(k)
        if old and abs(p - old) / old >= threshold:
            out.append({"vendor": k[0], "sku": k[1], "old": old, "new": p,
                        "change_pct": round((p - old) / old * 100, 1)})
    return sorted(out, key=lambda r: -abs(r["change_pct"]))

def best_vendor(current: dict, min_order: dict | None = None, qty: dict | None = None):
    """Cheapest vendor per SKU, honoring vendor minimum quantities."""
    best = {}
    for (vendor, sku), p in current.items():
        if min_order and qty and qty.get(sku, 0) < min_order.get((vendor, sku), 0):
            continue
        if sku not in best or p < best[sku]["price"]:
            best[sku] = {"vendor": vendor, "price": p}
    return best

def savings(current_vendor: dict, current: dict, qty: dict):
    """$ saved per period by switching each SKU to the cheapest vendor."""
    best = best_vendor(current)
    total = 0.0
    for sku, v in current_vendor.items():
        now = current.get((v, sku))
        if now is not None and sku in best:
            total += (now - best[sku]["price"]) * qty.get(sku, 0)
    return round(total, 2)
