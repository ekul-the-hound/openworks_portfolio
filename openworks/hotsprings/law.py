"""HS-18 Small law firm: IOLTA three-way reconciliation, court deadlines (business days), intake checklist."""
from datetime import date, timedelta

def three_way(bank_balance: float, trust_ledger_balance: float, client_ledgers: dict[str, float], tol=0.005):
    clients = round(sum(client_ledgers.values()), 2)
    negative = [c for c, b in client_ledgers.items() if b < 0]
    ok = abs(bank_balance - trust_ledger_balance) <= tol and abs(trust_ledger_balance - clients) <= tol and not negative
    return {"bank": bank_balance, "trust_ledger": trust_ledger_balance, "sum_client_ledgers": clients,
            "negative_client_balances": negative, "reconciled": ok,
            "note": "Attorney reviews and signs. Never move trust funds from this tool."}

def add_business_days(start: str, n: int, holidays: set[str] = frozenset()):
    d = date.fromisoformat(start)
    while n > 0:
        d += timedelta(days=1)
        if d.weekday() < 5 and d.isoformat() not in holidays:
            n -= 1
    return d.isoformat()

def deadline_calendar(trigger_date: str, rules: dict[str, dict], holidays: set[str] = frozenset()):
    """rules: {name: {days, business: bool}} -> dates (verify against applicable court rules)."""
    out = {}
    for name, r in rules.items():
        out[name] = (add_business_days(trigger_date, r["days"], holidays) if r.get("business")
                     else (date.fromisoformat(trigger_date) + timedelta(days=r["days"])).isoformat())
    return dict(sorted(out.items(), key=lambda kv: kv[1]))

def conflict_check(new_parties: list[str], existing_parties: list[str]):
    norm = lambda s: " ".join(s.lower().replace(",", " ").replace(".", " ").split())
    ex = {norm(p): p for p in existing_parties}
    return [ex[norm(p)] for p in new_parties if norm(p) in ex]
