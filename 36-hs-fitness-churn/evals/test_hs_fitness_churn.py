import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.hotsprings import fitness as e

def test_at_risk_and_consent():
    r = e.at_risk(D["members"], D["contacts"], 10)
    names = [m["name"] for m in r]
    assert "Lou" not in names and set(names) == {"Kay", "Max"}
    assert {m["name"]: m["can_text"] for m in r} == {"Kay": True, "Max": False}

def test_class_actions():
    c = {x["class"]: x["action"] for x in e.class_fill(D["classes"])}
    assert c == {"6am HIIT": "add a session", "2pm Yoga": "move/merge"}
