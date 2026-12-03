import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from datetime import date
from openworks.hotsprings import restaurant as e

def plan():
    f = e.covers_forecast({int(k): v for k, v in D["avg_covers_by_weekday"].items()}, date.fromisoformat(D["start"]))
    return f, {r["date"]: r["forecast"] for r in f}

def test_derby_saturday_is_busiest():
    _, m = plan()
    assert max(m, key=m.get) == "2027-04-10"
    assert m["2027-04-10"] > 2 * D["avg_covers_by_weekday"]["5"]

def test_order_draft_nets_out_on_hand():
    f, _ = plan()
    o = e.prep_pars(f, D["usage_per_cover"], D["on_hand"])
    total = sum(r["forecast"] for r in f)
    assert o["buns"] == __import__("math").ceil(total * 0.5 * 1.1 - 80)

def test_prime_cost():
    p = e.prime_cost(**D["last_week"])
    assert p["prime_cost_pct"] == 62.0
