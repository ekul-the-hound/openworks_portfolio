import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.hotsprings import seniorcare as e

def test_census_overtime_referrals():
    assert e.occupancy(D["occupied"], D["licensed_beds"]) == 85.4
    assert e.overtime(D["shifts"]) == {"C1": 8.0}
    f = e.referral_funnel(D["sources"])
    assert f["Family referral"]["move_in_rate"] == 50.0
