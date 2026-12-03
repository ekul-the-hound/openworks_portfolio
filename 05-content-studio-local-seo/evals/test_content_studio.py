import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.content import engine as e
from openworks.platform.db import connect
from openworks.platform import approvals

def test_overstock_and_weather_drive_ideas():
    ideas = " ".join(e.plan_ideas(D["inventory"], D["events"], D["weather"])).lower()
    assert "peaches" in ideas and "candles" not in ideas and "rain" in ideas

def test_complaints_escalated():
    for r in D["reviews"]:
        _, esc = e.review_reply(r)
        assert esc == (r["stars"] <= 2)

def test_posts_queue_for_approval_and_fit_limits():
    conn = connect(":memory:")
    e.queue_post(conn, "x", "word " * 200, "2026-12-05 09:00")
    assert approvals.pending(conn)[0]["status"] == "pending"
    assert len(e.gbp_post("x" * 3000)["text"]) <= 1500
