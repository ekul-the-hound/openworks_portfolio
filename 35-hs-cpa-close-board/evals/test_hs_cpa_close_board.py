import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.hotsprings import cpa as e

def test_board_worst_first():
    b = e.board(D["clients"])
    assert b[0]["client"] == "Lake Rentals LLC" and b[0]["status"] == "blocked"
    assert b[-1]["status"] == "ready"

def test_doc_request_and_capacity():
    r = e.doc_request(D["clients"][1])
    assert any("W-9" in a for a in r["asks"]) and "draft" in r["status"]
    assert e.season_capacity(**D["season"])["extra_staff_needed"] == 0
