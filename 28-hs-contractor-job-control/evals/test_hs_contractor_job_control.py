import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.hotsprings import contractor as e

def test_variance():
    v = e.job_variance(D["estimate"], D["actual"])
    assert v["over_budget"] and v["total_variance"] == 3300

def test_lien_sorted_soonest_first():
    t = e.lien_tracker(D["last_work_dates"], D["notice_days"], D["today"])
    assert t[0]["job"] == "J-201" and t[0]["days_left"] == 13   # Oct 1 + 75 days = Dec 15

def test_change_order_is_draft():
    c = e.change_order("J-201", "Add can lights", 400, 4, 85)
    assert c["total"] == 888.0 and "draft" in c["status"]
