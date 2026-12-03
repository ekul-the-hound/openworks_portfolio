import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.cashrec import engine as e

def test_variance_and_missing_deposit():
    rows, _ = e.reconcile(D["pos_days"], D["deposits"])
    st = {(r["location"], r["date"], r["type"]): r["status"] for r in rows}
    assert st[("Main St", "2026-11-02", "cash")] == "variance"
    assert st[("Airport", "2026-11-01", "cash")] == "missing deposit"
    assert st[("Main St", "2026-11-01", "card")] == "ok"

def test_summary_by_location():
    rows, _ = e.reconcile(D["pos_days"], D["deposits"])
    s = e.summary(rows)
    assert s["Main St"]["net_variance"] == -28.0 and s["Airport"]["issues"] == 1
