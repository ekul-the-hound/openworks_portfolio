"""Workflow 2 - AI bookkeeper with month-end close."""
import re
from collections import Counter, defaultdict
from statistics import mean, median

RULES = [  # rules first
    (r"tractor supply|feed|seed", "Supplies - Feed & Seed"),
    (r"shell|exxon|chevron|fuel", "Car & Truck"),
    (r"insurance|state farm", "Insurance"),
    (r"quickbooks|adobe|google workspace|subscription", "Software"),
    (r"home depot|lowe", "Repairs & Maintenance"),
]
REVIEW_THRESHOLD = 0.75

class Categorizer:
    """Rules -> model learned from your own corrections -> LLM fallback."""
    def __init__(self, llm=None):
        self.memory: dict[str, Counter] = defaultdict(Counter)
        self.llm = llm   # callable(description) -> (category, confidence)

    def learn(self, vendor: str, category: str):
        self.memory[vendor.lower()][category] += 1

    def categorize(self, description: str, vendor: str = ""):
        text = f"{vendor} {description}".lower()
        for pat, cat in RULES:
            if re.search(pat, text):
                return cat, 0.95, "rule"
        seen = self.memory.get(vendor.lower())
        if seen:
            cat, n = seen.most_common(1)[0]
            return cat, round(n / sum(seen.values()), 2), "learned"
        if self.llm:
            cat, conf = self.llm(description)
            return cat, conf, "llm"
        return "Uncategorized", 0.0, "none"

    def needs_review(self, conf):
        return conf < REVIEW_THRESHOLD

def match_receipt(receipt: dict, transactions: list[dict], days=3):
    """receipt {'vendor','amount','date'(YYYY-MM-DD)} -> best matching transaction."""
    from datetime import date
    rd = date.fromisoformat(receipt["date"])
    cands = [t for t in transactions
             if abs(abs(t["amount"]) - receipt["amount"]) < 0.01
             and abs((date.fromisoformat(t["date"]) - rd).days) <= days]
    return cands[0] if cands else None

def anomalies(transactions: list[dict]):
    flags, by_vendor, seen = [], defaultdict(list), {}
    for t in transactions:
        key = (t["vendor"], t["amount"], t["date"])
        if key in seen:
            flags.append(("duplicate", t))
        seen[key] = t
        by_vendor[t["vendor"]].append(t)
    for v, ts in by_vendor.items():
        amts = [abs(t["amount"]) for t in ts]
        if len(ts) == 1 and re.search(r"subscr|monthly|\.com", v.lower()):
            flags.append(("new subscription", ts[0]))
        if len(amts) >= 3:
            base = median(amts[:-1])
            if amts[-1] > 1.1 * base:
                flags.append(("price increase", ts[-1]))
            if amts[-1] > 3 * base:
                flags.append(("unusually large", ts[-1]))
    return flags

def reconcile(book_balance, bank_balance, unmatched: list[dict]):
    diff = round(bank_balance - book_balance, 2)
    return {"difference": diff, "reconciled": abs(diff) < 0.01, "unmatched": unmatched}

def quarterly_tax(net_profit_ytd, quarters_elapsed, income_rate=0.12, se_rate=0.153):
    """Rough estimated payment: SE tax on 92.35% + flat income-tax assumption."""
    annual = net_profit_ytd / quarters_elapsed * 4
    tax = annual * 0.9235 * se_rate + annual * income_rate
    return round(tax / 4, 2)

def cash_forecast(start_cash, weekly_in: list[float], weekly_out: list[float], floor=0):
    bal, out = start_cash, []
    for w, (i, o) in enumerate(zip(weekly_in, weekly_out), 1):
        bal += i - o
        out.append({"week": w, "balance": round(bal, 2), "shortfall": bal < floor})
    return out

def monthly_summary(this: dict, last: dict):
    """this/last: {'revenue':..,'expenses':{cat:amt}}"""
    p1 = this["revenue"] - sum(this["expenses"].values())
    p0 = last["revenue"] - sum(last["expenses"].values())
    chg = (p1 - p0) / abs(p0) * 100 if p0 else 0
    deltas = {c: this["expenses"].get(c, 0) - last["expenses"].get(c, 0) for c in this["expenses"]}
    cat, d = max(deltas.items(), key=lambda kv: abs(kv[1]))
    verb = "rose" if chg >= 0 else "fell"
    why = f"{cat.lower()} {'rose' if d > 0 else 'fell'} ${abs(d):,.0f}"
    return f"Profit {verb} {abs(chg):.0f}% because {why}."


def cpa_worksheet(net_profit_ytd, quarters_elapsed):
    """Estimate for discussion with your CPA - not tax advice."""
    return {"estimated_quarterly_payment": quarterly_tax(net_profit_ytd, quarters_elapsed),
            "label": "Planning estimate for your CPA. Not tax advice; assumes flat rates."}

def close_packet(month: str, recs: list[dict], flags: list, review_queue: list[dict], summary: str):
    """Everything the accountant needs for month-end, in one structure (export to PDF/Sheets)."""
    done = all(r["reconciled"] for r in recs)
    return {"month": month, "summary": summary, "reconciliations": recs, "all_reconciled": done,
            "anomalies": [{"flag": f, "transaction": t} for f, t in flags],
            "needs_review": review_queue,
            "status": "ready for accountant" if done and not review_queue else "open items"}
