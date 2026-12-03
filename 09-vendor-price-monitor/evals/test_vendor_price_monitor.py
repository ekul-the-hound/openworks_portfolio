import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.vendors import engine as e

def maps():
    return ({(v, s): p for v, s, p in D["previous"]}, {(v, s): p for v, s, p in D["current"]})

def test_price_changes_detected():
    prev, cur = maps()
    ch = {(c["vendor"], c["sku"]) for c in e.price_changes(prev, cur)}
    assert ch == {("Grainger", "VINYL-24"), ("SignWarehouse", "INK-C")}

def test_best_vendor_and_savings():
    _, cur = maps()
    b = e.best_vendor(cur)
    assert b["VINYL-24"]["vendor"] == "SignWarehouse" and b["INK-C"]["vendor"] == "SignWarehouse"
    assert e.savings(D["current_vendor"], cur, D["monthly_qty"]) == 85.0   # 6.5*10 + 5*4
