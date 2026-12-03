import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.knowledge import engine as e

def test_answer_has_citation():
    b = e.Binder(D["docs"])
    r = b.search("how do I change the press die")
    assert r and r[0]["source"].startswith("SOP-12")

def test_finds_drawing_location():
    r = e.Binder(D["docs"]).search("where is drawing D-440")
    assert r[0]["source"] == "Drawings index.md"

def test_safety_goes_to_human():
    assert e.needs_human("what's the lockout tagout step for the press?")
    assert not e.needs_human("when do orders ship?")

def test_no_match_returns_nothing():
    assert e.Binder(D["docs"]).search("zebra xylophone") == []
