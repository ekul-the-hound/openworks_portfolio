"""Workflow 13 - Targeted B2B prospecting + voice-matched outreach."""

def score(prospect: dict, ideal: dict):
    """Fit score 0-100 against the owner's ideal-customer profile.
    ideal: {types:[...], max_miles, keywords:[...]}"""
    s = 0
    if prospect.get("type") in ideal.get("types", []):
        s += 40
    if prospect.get("miles", 999) <= ideal.get("max_miles", 30):
        s += 25
    notes = (prospect.get("notes") or "").lower()
    s += min(25, 5 * sum(k in notes for k in ideal.get("keywords", [])))
    if prospect.get("contact_name"):
        s += 10
    return s

def shortlist(prospects, ideal, n=10, exclude: set | None = None):
    exclude = exclude or set()
    ranked = [(score(p, ideal), p) for p in prospects if p["name"] not in exclude]
    return [dict(p, fit=s) for s, p in sorted(ranked, key=lambda t: -t[0])[:n]]

def outreach_brief(prospect, owner_voice: dict, offer: str):
    """Structured brief the LLM skill turns into a draft (owner approves before sending)."""
    return {"to": prospect.get("contact_name") or prospect["name"],
            "why_them": prospect.get("notes", ""), "offer": offer,
            "voice": owner_voice, "max_words": 120, "call_to_action": "15-minute tasting/visit this week"}

def response_rate(sent: int, replies: int):
    return round(replies / sent * 100, 1) if sent else 0.0
