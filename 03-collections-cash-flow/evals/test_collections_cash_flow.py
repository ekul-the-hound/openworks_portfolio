import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.platform.db import connect
from openworks.platform import approvals
from openworks.receivables import engine as e

def test_reminders_wait_for_approval():
    conn = connect(":memory:")
    for i in D["invoices"]:
        r = e.risk_score(i["avg_days_late"], i["late_ratio"], i["amount"], i["days_past_due"])
        e.draft_reminder(conn, i, i["customer"], i["days_past_due"], r, i["sms_consent"])
    pend = approvals.pending(conn)
    assert pend and all(p["status"] == "pending" for p in pend)

def test_no_text_without_consent():
    conn = connect(":memory:")
    aid = e.draft_reminder(conn, {"id": 1, "amount": 100}, "X", 20, 0.9, sms_consent=False)
    payload = conn.execute("SELECT payload FROM approvals WHERE id=?", (aid,)).fetchone()[0]
    assert '"channel": "text"' not in payload

def test_risk_ranks_worst_payer_highest():
    rs = {i["customer"]: e.risk_score(i["avg_days_late"], i["late_ratio"], i["amount"], i["days_past_due"]) for i in D["invoices"]}
    assert max(rs, key=rs.get) == "Bell Builders"

def test_dso():
    assert e.dso(D["paid"])["Smith Co"] == 49.0
