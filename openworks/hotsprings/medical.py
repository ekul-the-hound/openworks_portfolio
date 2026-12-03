"""HS-05 Independent medical practice: PHI-free revenue cycle & access dashboard."""
from ..platform.compliance import require_deidentified

ALLOWED = {"date", "weekday", "provider", "slots", "booked", "no_shows", "payer", "bucket", "amount", "denial_reason", "count"}

def check(rows):
    return require_deidentified(rows, ALLOWED)

def fill_and_noshow(days: list[dict]):
    """days: {weekday, provider, slots, booked, no_shows} (aggregates only)."""
    by = {}
    for d in days:
        s = by.setdefault(d["weekday"], {"slots": 0, "booked": 0, "no_shows": 0})
        for k in s: s[k] += d[k]
    return {w: {"fill_pct": round(v["booked"] / v["slots"] * 100, 1),
                "no_show_pct": round(v["no_shows"] / v["booked"] * 100, 1) if v["booked"] else 0} for w, v in by.items()}

def overbook_suggestion(no_show_pct: float, slots: int):
    return int(slots * no_show_pct / 100 * 0.5)       # recover half the expected no-shows

def ar_by_payer(rows: list[dict]):
    out = {}
    for r in rows:
        p = out.setdefault(r["payer"], {"0-30": 0, "31-60": 0, "61-90": 0, "90+": 0})
        p[r["bucket"]] += r["amount"]
    for p in out.values():
        tot = sum(p.values())
        p["pct_over_60"] = round((p["61-90"] + p["90+"]) / tot * 100, 1) if tot else 0
    return out

def days_in_ar(total_ar: float, avg_daily_charges: float):
    return round(total_ar / avg_daily_charges, 1) if avg_daily_charges else None
