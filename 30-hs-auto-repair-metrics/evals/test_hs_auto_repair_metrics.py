import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.hotsprings import auto as e

def test_metrics():
    m = e.ro_metrics(D["orders"])
    assert m["by_tech"]["Ray"]["comeback_pct"] == 50.0 and m["by_tech"]["Lu"]["comeback_pct"] == 0
    assert m["parts_margin_pct"] == 40.0   # (1600-960)/1600
    assert e.effective_labor_rate(D["labor_sales"], D["hours_clocked"]) == 97.5
