"""Shared guardrails: PHI guard, Fair Housing lint, alcohol-ad lint, SMS consent, eligibility screen.
These are automated checks to catch obvious problems - not legal advice."""
import re

PHI_PATTERNS = {
    "ssn": r"\b\d{3}-\d{2}-\d{4}\b",
    "date_of_birth": r"\b(dob|date of birth|born)\b",
    "mrn": r"\b(mrn|medical record|chart #|patient id)\b",
    "phone": r"\b\(?\d{3}\)?[-.\s]\d{3}[-.\s]\d{4}\b",
    "email": r"\b[\w.+-]+@[\w-]+\.[\w.]+\b",
    "full_date": r"\b\d{1,2}/\d{1,2}/(19|20)\d{2}\b",
    "named_patient": r"\b(?i:patient|pt)[:\s]+[A-Z][a-z]+\s+[A-Z][a-z]+",
}

def phi_guard(text: str):
    """Return the identifier types found. Medical/dental workflows refuse input when any are present
    (ChatGPT Business has no BAA - use de-identified aggregates only)."""
    hits = [k for k, p in PHI_PATTERNS.items() if re.search(p, text, re.I if k not in ("named_patient",) else 0)]
    return {"ok": not hits, "found": hits}

def require_deidentified(rows: list[dict], allowed_fields: set[str]):
    bad = sorted({k for r in rows for k in r if k not in allowed_fields})
    return {"ok": not bad, "disallowed_fields": bad}

FAIR_HOUSING = [
    r"\bno (kids|children)\b", r"\badults? only\b", r"\bperfect for (retirees|singles|couples|young professionals)\b",
    r"\bchristian\b", r"\b(white|black|hispanic|asian) (neighborhood|area)\b", r"\bno (section 8|vouchers)\b",
    r"\bable[- ]bodied\b", r"\bexclusive neighborhood\b", r"\bmature (couple|person)s?\b", r"\bbachelor pad\b",
    r"\bno wheelchairs?\b", r"\bsafe for families\b",
]

def fair_housing_lint(text: str):
    hits = [m.group(0) for p in FAIR_HOUSING for m in [re.search(p, text, re.I)] if m]
    return {"ok": not hits, "flagged": hits,
            "note": "Describe the property, not the people. Review flagged phrases before publishing."}

ALCOHOL = [r"\bbottomless\b", r"\ball you can drink\b", r"\bunlimited (drinks|beer|shots)\b", r"\bfree (drinks|shots|beer)\b",
           r"\bspring break\b", r"\bcollege\b", r"\bkids?\b", r"\bget (wasted|hammered|drunk)\b", r"\bchug\b",
           r"\bdrink(ing)? (contest|challenge)\b"]

def alcohol_ad_lint(text: str):
    hits = [m.group(0) for p in ALCOHOL for m in [re.search(p, text, re.I)] if m]
    return {"ok": not hits, "flagged": hits,
            "note": "Checks common problem phrases (inducements, appeals to minors, overconsumption). Confirm with Arkansas ABC rules."}

def sms_allowed(contacts: list[dict], hour: int | None = None):
    """TCPA-minded filter: written consent, not opted out, and inside 8am-9pm local."""
    if hour is not None and not (8 <= hour < 21):
        return []
    return [c for c in contacts if c.get("sms_consent") and not c.get("opted_out")]

def openworks_eligible(business: dict):
    """OpenWorks pilot: independently owned U.S. small businesses; excludes software/SaaS, VC-backed, PE-owned."""
    reasons = []
    if business.get("country", "US") != "US": reasons.append("not U.S.-based")
    if business.get("software_saas"): reasons.append("software/SaaS business")
    if business.get("vc_backed"): reasons.append("venture-backed")
    if business.get("pe_owned"): reasons.append("private-equity owned")
    if not business.get("independent", True): reasons.append("not independently owned")
    return {"eligible": not reasons, "reasons": reasons}
