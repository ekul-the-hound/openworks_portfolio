import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.ads import engine as e

def test_thin_campaign_not_moved():
    r = e.weekly_review(D["campaigns"], D["current_spend"], D["weekly_budget"])
    assert "tiktok_test" in r["thin_data"]
    assert r["proposed"]["tiktok_test"] == D["current_spend"]["tiktok_test"]

def test_moves_are_capped_20pct():
    r = e.weekly_review(D["campaigns"], D["current_spend"], D["weekly_budget"])
    for c, v in r["proposed"].items():
        assert abs(v - D["current_spend"][c]) <= 0.2 * D["current_spend"][c] + 0.01

def test_all_thin_means_no_change():
    thin = {"a": {"clicks": 50, "conv": 1, "value": 10}}
    r = e.weekly_review(thin, {"a": 200}, 200)
    assert "not enough data" in r["recommendation"].lower()

def test_no_false_winner():
    assert e.ab_test(50, 1000, 51, 1000)["winner"] is None
