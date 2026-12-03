import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.hotsprings import lawn as e

def test_two_clean_routes():
    r = [set(g) for g in e.cluster_routes(D["stops"], 2)]
    assert {"A", "B", "C"} in r and {"D", "E", "F"} in r

def test_record_missing_fields():
    issues = e.application_record_check(D["records"])
    assert issues == [{"index": 1, "missing": ["applicator_license", "epa_reg_no"]}]
