import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.hotsprings import hvac as e

def test_heat_wave_over_capacity():
    f = e.call_forecast(D["base_calls_per_day"], D["highs"], D["lows"])
    a = e.capacity_alert(f, D["techs"])
    assert 3 in a["over_days"] and "pause" in a["ad_advice"]

def test_agreement_targets():
    t = e.renewal_targets(D["customers"])
    assert t[0]["name"] == "Hill" and all(not c["has_agreement"] for c in t)

def test_margin_check():
    assert not e.margin_check(400, 150, 3)["ok"]
