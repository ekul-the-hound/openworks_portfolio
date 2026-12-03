import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.inventory import engine as e

def test_low_items_reordered_in_case_packs():
    r = {x["sku"]: x for x in e.reorder_list(D["items"])}
    assert "CNDL-01" in r and "MUG-02" not in r
    assert r["CNDL-01"]["order_qty"] % 12 == 0

def test_most_urgent_first():
    assert e.reorder_list(D["items"])[0]["sku"] == "CNDL-01"

def test_dead_stock():
    assert e.dead_stock(D["items"]) == ["SCRF-04"]
