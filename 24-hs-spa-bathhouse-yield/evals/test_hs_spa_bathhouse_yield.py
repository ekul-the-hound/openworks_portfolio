import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.hotsprings import spa as e

def test_derby_up_february_down_capped():
    p = {x["date"]: x for x in e.yield_plan(D["dates"], D["base_price"])}
    hi, lo = p["2027-04-10"]["prices"]["Massage 60"], p["2027-02-02"]["prices"]["Massage 60"]
    assert lo < 110 < hi <= 110 * 1.15 + 5
    assert p["2027-02-02"]["offer_locals_package"]

def test_revpath_and_gift_cards():
    assert e.revpath(D["revenue"], D["rooms"], D["open_hours"]) == 32.86
    assert e.gift_card_liability(D["sold"], D["redeemed"])["outstanding"] == 280
