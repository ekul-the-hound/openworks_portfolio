import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.hotsprings import law as e

def test_negative_client_ledger_blocks_reconciliation():
    r = e.three_way(D["bank_balance"], D["trust_ledger_balance"], D["client_ledgers"])
    assert not r["reconciled"] and r["negative_client_balances"] == ["Ortiz"]

def test_business_days_skip_holidays():
    c = e.deadline_calendar(D["trigger_date"], D["rules"], set(D["holidays"]))
    assert c["response to motion"] == "2026-12-28" and c["answer due"] == "2027-01-03"

def test_conflict():
    assert e.conflict_check(D["new_parties"], D["existing_parties"]) == ["Lane Robert"]
