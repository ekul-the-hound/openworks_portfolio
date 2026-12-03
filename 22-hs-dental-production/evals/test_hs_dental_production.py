import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.hotsprings import dental as e

def test_off_track_and_needed_per_day():
    p = e.production_tracker(D["goal_month"], D["days_worked"], D["days_total"], D["produced"], D["scheduled_remaining"])
    assert not p["on_track"] and p["gap"] == 13000 and p["needed_per_remaining_day"] == 1300

def test_recall_and_mix():
    assert e.recall_gap(0, D["due_count"], D["scheduled_count"])["reappointment_pct"] == 65.0
    assert list(e.payer_mix(D["deposits_by_payer"]))[0] == "Delta Dental"
