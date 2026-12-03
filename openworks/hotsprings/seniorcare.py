"""HS-17 Senior care (assisted living / in-home): census, caregiver overtime, referral funnel (de-identified)."""

def occupancy(occupied: int, licensed_beds: int):
    return round(occupied / licensed_beds * 100, 1) if licensed_beds else 0

def overtime(shifts: list[dict], ot_threshold=40):
    by = {}
    for s in shifts:
        by[s["caregiver"]] = by.get(s["caregiver"], 0) + s["hours"]
    return {c: round(h - ot_threshold, 1) for c, h in by.items() if h > ot_threshold}

def referral_funnel(sources: dict[str, dict]):
    """{source: {inquiries, tours, move_ins}}"""
    return {s: {"tour_rate": round(v["tours"] / v["inquiries"] * 100, 1) if v["inquiries"] else 0,
                "move_in_rate": round(v["move_ins"] / v["inquiries"] * 100, 1) if v["inquiries"] else 0, **v}
            for s, v in sorted(sources.items(), key=lambda kv: -kv[1]["move_ins"])}

def ar_private_pay(aging: list[dict]):
    return {"over_30": round(sum(a["amount"] for a in aging if a["days"] > 30), 2),
            "accounts_over_60": sum(1 for a in aging if a["days"] > 60)}
