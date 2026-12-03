import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.hotsprings import retail as e

def test_derby_staffing_higher():
    s = e.staffing({int(k): v for k, v in D["avg_sales_by_hour"].items()}, D["day"])
    assert s["staff_by_hour"][14] >= 4

def test_sell_through_and_consignment():
    st = e.sell_through(D["units_sold"], D["units_received"])
    assert st["QUARTZ-S"] == 75.0 and st["SOAP-L"] == 12.5
    assert e.consignment_settlement(D["consignment"]) == {"Ella": 90.0, "Tom": 51.0}

def test_claims_flagged():
    assert not e.listing_claims_check(D["listing"])["ok"]
