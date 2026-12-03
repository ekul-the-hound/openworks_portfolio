import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.hotsprings import salon as e

def test_overdue_and_consent():
    iv = e.rebook_interval(D["visits_by_client"])
    od = e.overdue_clients(D["visits_by_client"], D["today"], iv)
    assert set(od) == {"Ava", "Ben", "Dee"}
    assert e.fill_offer_list(od, D["contacts"], 14) == ["Ben"]
    assert e.fill_offer_list(od, D["contacts"], 22) == []

def test_empty_chairs():
    assert e.empty_chair_hours(D["capacity_hours"], D["booked_hours"])["Mo"] == 12
