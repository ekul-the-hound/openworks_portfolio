import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.hotsprings import medical as e
from openworks.platform.compliance import phi_guard

def test_refuses_phi_text_and_fields():
    assert not phi_guard(D["bad_input"])["ok"]
    assert not e.check([{"weekday": "Tue", "patient_name": "x"}])["ok"]
    assert e.check(D["days"] + D["ar_rows"])["ok"]

def test_tuesday_no_shows():
    f = e.fill_and_noshow(D["days"])
    assert f["Tue"]["no_show_pct"] > f["Thu"]["no_show_pct"]

def test_ar_over_60():
    a = e.ar_by_payer(D["ar_rows"])
    assert a["BCBS"]["pct_over_60"] == 30.0
