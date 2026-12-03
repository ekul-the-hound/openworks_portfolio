import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.trades import engine as e

def test_notes_to_line_items_and_code_list():
    items, rooms = e.parse_notes(D["site_notes"])
    assert {"item": "gfci", "qty": 2} in items and "kitchen" in rooms
    assert e.code_checklist(rooms)

def test_tiers_increase():
    items, _ = e.parse_notes(D["site_notes"])
    m, _ = e.price_materials(items, D["price_list"])
    t = e.tiers(m, e.labor_hours(items, building_age=D["building_age"]))
    assert t["good"] < t["better"] < t["best"]

def test_quote_extraction_flags_unparsed():
    r = e.extract_quote_lines(D["quote_text"])
    assert len(r["lines"]) == 3 and r["needs_review"]

def test_invoice_routed_and_over_budget():
    r = e.route_invoice(D["invoice_text"], D["jobs"])
    assert r["job"] == "J-102" and r["amount"] == 1250.0 and r["over_budget"]
