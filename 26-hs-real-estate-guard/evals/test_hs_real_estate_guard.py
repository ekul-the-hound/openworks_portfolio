import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.hotsprings import realestate as e

def test_deadlines():
    d = {x["item"]: x for x in e.deadlines(D["contract_date"], D["terms"], D["today"])}
    assert d["inspection"]["status"] == "due soon" and d["closing"]["status"] == "ok"

def test_fair_housing():
    assert len(e.listing_check(D["listing_bad"])["flagged"]) >= 3
    assert e.listing_check(D["listing_good"])["ok"]

def test_dom_flag():
    r = e.dom_vs_market(D["my_dom"], D["market_dom"])
    assert r["listings"]["12 Cove Ln"]["review_price"] and not r["listings"]["40 Ridge Rd"]["review_price"]
