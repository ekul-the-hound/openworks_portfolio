"""Workflow 14 - After-hours lead response + booking."""
import re
from datetime import datetime

INTENTS = {
    "emergency": r"no heat|no ac|leak|flood|burst|sparking|smoke|emergency|not working",
    "quote": r"quote|estimate|how much|price|cost",
    "booking": r"appointment|schedule|book|available|come out",
    "complaint": r"refund|unhappy|terrible|complain|still broken|angry",
}

def classify(message: str):
    m = message.lower()
    hits = [k for k, pat in INTENTS.items() if re.search(pat, m)]
    if "complaint" in hits:
        return "complaint"
    for k in ("emergency", "booking", "quote"):
        if k in hits:
            return k
    return "general"

def after_hours(ts: datetime, open_hour=8, close_hour=17, open_days=range(0, 5)):
    return ts.weekday() not in open_days or not (open_hour <= ts.hour < close_hour)

def draft_reply(intent: str, name: str, templates: dict, slots: list[str]):
    """Only owner-approved templates are used. Complaints are never auto-answered."""
    if intent == "complaint":
        return None, "escalate"
    t = templates.get(intent) or templates["general"]
    text = t.format(name=name or "there", slots=", ".join(slots[:3]) or "the next business day")
    mode = "auto_send_ok" if intent in templates.get("_auto_ok", []) else "needs_approval"
    return text, mode

def speed_to_lead(received: datetime, replied: datetime):
    return round((replied - received).total_seconds() / 60, 1)
