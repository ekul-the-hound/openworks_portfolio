import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.prospecting import engine as e

def test_best_fit_first_and_off_profile_last():
    s = e.shortlist(D["prospects"], D["ideal"])
    assert s[0]["name"] == "Hearth & Vine"
    names = [p["name"] for p in s]
    assert names.index("Big Box Grocery") > names.index("Bean There")

def test_brief_is_short_and_needs_cta():
    b = e.outreach_brief(D["prospects"][0], D["voice"], D["offer"])
    assert b["max_words"] <= 120 and b["call_to_action"]
