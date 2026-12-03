import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.freight import engine as e

def rc():
    return {s: {z: [tuple(t) for t in tiers] for z, tiers in zones.items()} for s, zones in D["rate_card"].items()}

def test_overcharges_found():
    o = e.audit(D["shipments"], rc(), D["residential_fee"])
    assert {x["tracking"] for x in o} == {"1Z002", "1Z003"}

def test_recoverable_total():
    o = e.audit(D["shipments"], rc(), D["residential_fee"])
    assert e.claim_summary(o)["total_recoverable"] == 9.25   # 3.25 + 3.00 + 3.00

def test_duplicates():
    assert [d["tracking"] for d in e.duplicate_tracking(D["shipments"])] == ["1Z003"]
