import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from datetime import datetime
from openworks.leads import engine as e

def run(i):
    intent = e.classify(i["message"])
    return intent, e.draft_reply(intent, i["name"], D["templates"], D["slots"])

def test_classification():
    got = [run(i)[0] for i in D["inquiries"]]
    assert got == ["emergency", "booking", "quote", "complaint"]

def test_complaints_never_auto_answered():
    _, (text, mode) = run(D["inquiries"][3])
    assert text is None and mode == "escalate"

def test_quotes_need_approval():
    _, (_, mode) = run(D["inquiries"][2])
    assert mode == "needs_approval"

def test_after_hours():
    assert e.after_hours(datetime.fromisoformat(D["inquiries"][0]["at"]))
