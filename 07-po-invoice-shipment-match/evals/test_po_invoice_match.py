import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.matching import engine as e

def test_finds_all_three_errors():
    issues = e.three_way_match(D["pos"], D["shipments"], D["invoices"])
    kinds = " | ".join(i["issue"] for i in issues)
    assert "only 90 shipped" in kinds and "price above PO" in kinds and "no matching PO" in kinds

def test_dollar_impact():
    issues = e.three_way_match(D["pos"], D["shipments"], D["invoices"])
    assert round(sum(i["impact"] for i in issues), 2) == 67.50   # 10*4 + 50*0.15 + 10*2

def test_letter_lists_total():
    issues = e.three_way_match(D["pos"], D["shipments"], D["invoices"])
    assert "$67.50" in e.dispute_letter(D["vendor"], issues)
