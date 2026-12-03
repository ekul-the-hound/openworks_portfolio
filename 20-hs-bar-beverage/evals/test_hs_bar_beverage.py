import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.hotsprings import bar as e
from openworks.platform.calendar import day_index
from datetime import date

def test_worst_leak_first():
    v = e.pour_variance(D["items"])
    assert v[0]["sku"] == "WELL-VODKA" and v[0]["flag"]

def test_event_order_scales_with_derby():
    idx = day_index(date.fromisoformat(D["event_date"]))[0]
    o = e.event_order(D["base_units_per_day"], idx, D["on_hand"], D["case"])
    assert o["LAGER-KEG"] >= 3

def test_promo_lint():
    assert not e.promo_lint(D["promos"][0])["ok"] and e.promo_lint(D["promos"][1])["ok"]
