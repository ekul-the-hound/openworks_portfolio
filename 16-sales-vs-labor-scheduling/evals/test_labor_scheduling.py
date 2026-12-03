import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.scheduling import engine as e

def needed():
    return e.staff_needed({int(h): s for h, s in D["forecast_sales_by_hour"].items()}, D["sales_per_labor_hour"], D["minimum"])

def test_minimum_staff_respected():
    assert min(needed().values()) >= D["minimum"]

def test_finds_overstaffed_afternoon():
    sched = {int(h): n for h, n in D["scheduled"].items()}
    c = {x["hour"]: x for x in e.compare(sched, needed())}
    assert c[14]["note"] == "overstaffed" and c[15]["note"] == "overstaffed"
    assert e.hours_saved(sched, needed()) > 0
