import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.pricing import engine as e

def test_grid_positions():
    g = {r["item"]: r for r in e.price_grid(D["mine"], D["competitors"])}
    assert g["burger"]["position"] == "below market" and g["shake"]["position"] == "above market"

def test_suggestions_capped_and_margin_safe():
    s = e.suggestions(e.price_grid(D["mine"], D["competitors"]), D["unit_cost"])
    for x in s:
        assert abs(x["to"] - x["from"]) <= 0.10 * x["from"] + 0.25
        assert x["to"] >= D["unit_cost"][x["item"]] / 0.35 - 0.25
