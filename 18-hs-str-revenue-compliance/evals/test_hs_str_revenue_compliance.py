import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.hotsprings import str_host as e

def test_derby_underpriced_flagged_booked_skipped():
    g = {x["date"]: x for x in e.pricing_gaps(D["my_rates"], D["comp_median"], set(D["booked"]))}
    assert g["2027-04-10"]["action"] == "raise" and "2027-04-11" not in g

def test_january_overpriced_lowered():
    g = {x["date"]: x for x in e.pricing_gaps(D["my_rates"], D["comp_median"], set(D["booked"]))}
    assert g["2027-01-26"]["action"] == "lower"

def test_owner_statement_flags_missing_deposit():
    s = e.owner_statement(D["payouts"], D["deposits"], D["mgmt_fee_pct"], D["cleaning"])
    assert not s["ready"] and s["unmatched_payouts"][0]["booking"] == "B3"

def test_license_and_fair_housing():
    assert e.license_fee(D["max_occupancy"]) == 400
    assert e.compliance_due(D["license_expires"], D["today"])["renew_now"]
    assert not e.listing_lint(D["listing"])["ok"]
