"""HS-15 Tourist retail (gifts, crystals, antiques, galleries): sell-through, event staffing, consignment."""
import math
from datetime import date
from ..platform.calendar import day_index

def sell_through(units_sold: dict[str, int], units_received: dict[str, int]):
    return {s: round(units_sold.get(s, 0) / r * 100, 1) for s, r in units_received.items() if r}

def staffing(avg_sales_by_hour: dict[int, float], d: str, sales_per_staff_hour=150, minimum=1):
    idx, why = day_index(date.fromisoformat(d))
    return {"date": d, "index": idx, "drivers": why,
            "staff_by_hour": {h: max(minimum, math.ceil(s * idx / sales_per_staff_hour)) for h, s in avg_sales_by_hour.items()}}

def consignment_settlement(sales: list[dict], split: float = 0.6):
    """sales: {consignor, item, price} -> what each consignor is owed (split = consignor share)."""
    out = {}
    for s in sales:
        out[s["consignor"]] = round(out.get(s["consignor"], 0) + s["price"] * split, 2)
    return out

GEM_RISK = [r"\bheal(s|ing)?\b", r"\bcures?\b", r"\bgenuine diamond\b", r"\bnatural\b(?!.*\b(treated|heated)\b)"]

def listing_claims_check(text: str):
    import re
    hits = [p for p in GEM_RISK if re.search(p, text, re.I)]
    return {"ok": not hits, "flagged": hits,
            "note": "Avoid health claims; disclose gemstone treatments (FTC Jewelry Guides)."}
