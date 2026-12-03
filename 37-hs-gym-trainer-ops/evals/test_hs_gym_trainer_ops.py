import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
from openworks.hotsprings import trainer as e

def test_renewals_and_expiring_first():
    p = {x["client"]: x for x in e.package_status(D["packages"], D["today"])}
    assert p["Ana"]["status"] == "renew soon"
    assert p["Bo"]["status"].startswith("expiring in 9 days with 6")
    assert p["Cy"]["status"] == "ok"
    assert e.package_status(D["packages"], D["today"])[-1]["client"] == "Cy"

def test_deferred_revenue():
    assert e.deferred_revenue(D["packages"]) == 1110.0   # 60 + 6*65 + 12*55

def test_payouts_both_pay_types():
    p = e.trainer_payouts(D["sessions"], D["comp"], D["available_hours"])
    assert p["Cole"]["pay"] == 60 and p["Cole"]["gym_share"] == 65
    assert p["Dani"]["pay"] == 66.0 and p["Dani"]["utilization_pct"] == 20.0

def test_adherence_and_progression_safety():
    a = {x["client"]: x for x in e.adherence(D["clients"])}
    assert a["Bo"]["check_in"] and not a["Ana"]["check_in"]
    g = {x["client"]: x for x in e.progression(D["log"])}
    assert g["Ana"]["suggestion"] == "add load" and g["Ana"]["next"] == 42.5
    assert g["Bo"]["suggestion"] == "hold or reduce load"
    assert g["Cy"]["suggestion"].startswith("stop") and g["Cy"]["next"] == 135

def test_referrals_convert_best():
    f = e.trial_funnel(D["leads"])
    assert list(f)[0] == "Member referral" and f["Member referral"]["lead_to_member_pct"] == 100.0
