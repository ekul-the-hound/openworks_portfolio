import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.hotsprings import lodging as e

def test_pace_recommendations():
    p = {x["date"]: x for x in e.pace(D["on_books"], D["last_year"], D["rooms"])}
    assert "raise rate floor" in p["2027-04-09"]["recommendation"]
    assert "behind last year" in p["2027-04-10"]["recommendation"]
    assert "discount" in p["2027-01-26"]["recommendation"]

def test_housekeeping():
    assert e.housekeeping(D["departures"], D["stayovers"])["housekeepers"] == 2

def test_group_block_release():
    g = e.group_block(10, ["2027-04-09", "2027-04-10"], 189)
    assert g["release_date"] == "2027-03-19" and "draft" in g["status"]
