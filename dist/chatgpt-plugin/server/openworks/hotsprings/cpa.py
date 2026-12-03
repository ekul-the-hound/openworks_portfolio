"""HS-19 Accounting/bookkeeping firm: multi-client close readiness & season capacity."""
import math

def readiness(client: dict):
    """client: {name, days_since_bank_sync, uncategorized, missing_w9, unreconciled_accounts, docs_requested_open}"""
    score = 100
    score -= min(30, client.get("days_since_bank_sync", 0) * 2)
    score -= min(25, client.get("uncategorized", 0) // 4)
    score -= 10 * client.get("missing_w9", 0)
    score -= 10 * client.get("unreconciled_accounts", 0)
    score -= 5 * client.get("docs_requested_open", 0)
    score = max(0, score)
    return {"client": client["name"], "score": score, "status": "ready" if score >= 80 else "blocked" if score < 50 else "needs docs"}

def board(clients: list[dict]):
    return sorted((readiness(c) for c in clients), key=lambda r: r["score"])

def doc_request(client: dict):
    asks = []
    if client.get("missing_w9"): asks.append(f"W-9s for {client['missing_w9']} vendors")
    if client.get("days_since_bank_sync", 0) > 7: asks.append("reconnect bank feed or send statements")
    if client.get("uncategorized"): asks.append(f"answers on {client['uncategorized']} uncategorized transactions")
    return {"client": client["name"], "asks": asks, "status": "draft - staff approves before sending"}

def season_capacity(returns_expected: int, hours_per_return: float, staff: int, weeks: int, hours_per_week=50):
    need = returns_expected * hours_per_return
    have = staff * weeks * hours_per_week
    return {"hours_needed": need, "hours_available": have, "gap_hours": max(0, need - have),
            "extra_staff_needed": math.ceil(max(0, need - have) / (weeks * hours_per_week))}
