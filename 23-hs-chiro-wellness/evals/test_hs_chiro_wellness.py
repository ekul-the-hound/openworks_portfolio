import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.hotsprings import chiro as e

def test_completion_and_dropout_point():
    r = e.plan_completion(D["plans"])
    assert r["completion_pct"] == 40.0 and r["avg_visit_at_dropout"] == 4.5

def test_template():
    t = e.template_change({int(k): v for k, v in D["hour_fill"].items()})
    assert 12 in t["consolidate"] and 8 in t["open_more"]
