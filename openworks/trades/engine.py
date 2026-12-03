"""Workflow 6 - Trades estimating and job-costing system."""
import re
from statistics import mean

UNIT_HOURS = {"outlet": 0.5, "gfci": 0.75, "switch": 0.4, "light": 1.0, "ft": 0.05, "panel": 8.0}
CODE_CHECKS = {
    "kitchen": ["GFCI on countertop receptacles", "Two 20A small-appliance circuits", "AFCI where required"],
    "bathroom": ["GFCI on all receptacles", "Dedicated 20A circuit"],
    "panel": ["Permit required", "Grounding/bonding inspection"],
    "outdoor": ["GFCI + weather-resistant in-use covers"],
}

def parse_notes(text: str):
    """'6 outlets, 2 GFCI in kitchen, 40 ft run' -> line items."""
    items = []
    for qty, word in re.findall(r"(\d+)\s*(ft|outlets?|gfci|switch(?:es)?|lights?|panels?)", text.lower()):
        key = word.rstrip("s").replace("switche", "switch")
        items.append({"item": key, "qty": int(qty)})
    rooms = [r for r in CODE_CHECKS if r in text.lower()]
    return items, rooms

def price_materials(items, price_list: dict, last_quote: dict | None = None):
    total, increases = 0.0, []
    for it in items:
        p = price_list.get(it["item"], 0)
        total += p * it["qty"]
        if last_quote and p > last_quote.get(it["item"], p):
            increases.append((it["item"], last_quote[it["item"]], p))
    return round(total, 2), increases

def labor_hours(items, history_ratio=1.0, building_age=0, crew_factor=1.0):
    """Base unit hours x actual/estimated ratio from past jobs x age adjustment."""
    base = sum(UNIT_HOURS.get(i["item"], 0.5) * i["qty"] for i in items)
    age = 1.0 + min(building_age, 80) / 200       # older houses take longer
    return round(base * history_ratio * age * crew_factor, 1)

def tiers(materials, hours, rate=85, markup=0.25):
    base = (materials + hours * rate) * (1 + markup)
    return {"good": round(base, 2), "better": round(base * 1.18, 2), "best": round(base * 1.4, 2)}

CODE_DISCLAIMER = ("Reminder list only - not a code-compliance determination. "
                   "Verify against the code edition adopted by your local authority (AHJ).")

def code_checklist(rooms):
    return sorted({c for r in rooms for c in CODE_CHECKS[r]})

def history_ratio(jobs: list[dict], job_type=None):
    js = [j for j in jobs if j.get("actual_hours") and (job_type is None or j["job_type"] == job_type)]
    return round(mean(j["actual_hours"] / j["est_hours"] for j in js), 2) if js else 1.0

def job_cost_variance(job):
    return {"hours": job["actual_hours"] - job["est_hours"],
            "materials": round(job["actual_materials"] - job["est_materials"], 2)}

def win_rate(bids: list[dict], key="job_type"):
    out = {}
    for b in bids:
        s = out.setdefault(b[key], [0, 0]); s[0] += b["won"]; s[1] += 1
    return {k: round(w / n, 2) for k, (w, n) in out.items()}


def route_invoice(invoice_text: str, jobs: list[dict]):
    """Match a subcontractor/vendor invoice to a job by job number, address or customer name."""
    t = invoice_text.lower()
    best, hits = None, 0
    for j in jobs:
        keys = [j.get("job_no", ""), j.get("address", ""), j.get("customer", "")]
        n = sum(1 for k in keys if k and k.lower() in t)
        if n > hits:
            best, hits = j, n
    amt = re.findall(r"total[^0-9$]*\$?([0-9,]+\.?[0-9]*)", t)
    amount = float(amt[-1].replace(",", "")) if amt else None
    over = bool(best and amount and best.get("budget_remaining") is not None
                and amount > best["budget_remaining"])
    return {"job": best["job_no"] if best else None, "amount": amount, "over_budget": over,
            "confidence": "high" if hits >= 2 else "low" if hits else "none"}

LINE = re.compile(r"^\s*(?P<qty>\d+(?:\.\d+)?)\s*(?:x|ea|pcs?)?\s+(?P<desc>.+?)\s+\$?(?P<price>\d[\d,]*\.\d{2})\s*$", re.I)

def extract_quote_lines(text: str):
    """Pull 'qty description price' lines from supplier quote text. Unparsed lines with numbers are flagged."""
    lines, flagged = [], []
    for raw in text.splitlines():
        if not raw.strip():
            continue
        m = LINE.match(raw)
        if m:
            lines.append({"qty": float(m["qty"]), "description": m["desc"].strip(),
                          "unit_price": float(m["price"].replace(",", ""))})
        elif re.search(r"\d", raw):
            flagged.append(raw.strip())
    return {"lines": lines, "needs_review": flagged}
