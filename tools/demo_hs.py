"""Demo data (fictional Hot Springs businesses) and evals for workflows 17-36."""

DEMO_HS = {
"17-hs-restaurant-prime-cost": {
  "avg_covers_by_weekday": {"0": 60, "1": 65, "2": 70, "3": 85, "4": 140, "5": 160, "6": 110},
  "start": "2027-04-05", "usage_per_cover": {"burger_patty_lb": 0.25, "fries_lb": 0.3, "buns": 0.5},
  "on_hand": {"burger_patty_lb": 40, "fries_lb": 50, "buns": 80}, "avg_check": 24.0, "target_labor_pct": 0.28, "wage": 14.0,
  "last_week": {"sales": 21500, "cogs": 6880, "labor": 6450}},
"18-hs-str-revenue-compliance": {
  "my_rates": {"2027-04-09": 210, "2027-04-10": 220, "2027-04-11": 190, "2027-01-26": 180, "2027-01-27": 180},
  "comp_median": {"2027-04-09": 300, "2027-04-10": 420, "2027-04-11": 260, "2027-01-26": 140, "2027-01-27": 140},
  "booked": ["2027-04-11"],
  "payouts": [{"booking": "B1", "amount": 812.40}, {"booking": "B2", "amount": 455.00}, {"booking": "B3", "amount": 1290.00}],
  "deposits": [{"date": "2027-03-03", "amount": 812.40}, {"date": "2027-03-05", "amount": 455.00}],
  "mgmt_fee_pct": 0.2, "cleaning": 300, "max_occupancy": 8, "license_expires": "2027-02-01", "today": "2026-12-28",
  "listing": "Lakefront cabin with hot tub - perfect for retirees, adults only. Walk to Oaklawn shuttle."},
"19-hs-lodging-pickup": {
  "rooms": 24, "on_books": {"2027-04-09": 18, "2027-04-10": 15, "2027-01-26": 5},
  "last_year": {"2027-04-09": 12, "2027-04-10": 20, "2027-01-26": 6}, "departures": 10, "stayovers": 12},
"20-hs-bar-beverage": {
  "items": [{"sku": "WELL-VODKA", "sold_units": 400, "oz_per_unit": 1.5, "start_oz": 900, "received_oz": 600, "end_oz": 780},
            {"sku": "BOURBON-1", "sold_units": 200, "oz_per_unit": 1.5, "start_oz": 500, "received_oz": 0, "end_oz": 198},
            {"sku": "IPA-KEG", "sold_units": 600, "oz_per_unit": 16, "start_oz": 3968, "received_oz": 7936, "end_oz": 2200}],
  "base_units_per_day": {"IPA-KEG": 1.2, "LAGER-KEG": 1.5}, "event_date": "2027-04-10",
  "on_hand": {"IPA-KEG": 1, "LAGER-KEG": 1}, "case": {"IPA-KEG": 1, "LAGER-KEG": 1},
  "promos": ["Derby Day bottomless mimosas!", "Race day bourbon flight - three pours, $18"]},
"21-hs-medical-practice": {
  "days": [{"weekday": "Tue", "provider": "A", "slots": 40, "booked": 36, "no_shows": 7},
           {"weekday": "Tue", "provider": "B", "slots": 40, "booked": 34, "no_shows": 6},
           {"weekday": "Thu", "provider": "A", "slots": 40, "booked": 38, "no_shows": 2}],
  "ar_rows": [{"payer": "Medicare", "bucket": "0-30", "amount": 42000}, {"payer": "Medicare", "bucket": "90+", "amount": 6000},
              {"payer": "BCBS", "bucket": "61-90", "amount": 9000}, {"payer": "BCBS", "bucket": "0-30", "amount": 21000}],
  "bad_input": "Patient: Mary Jones DOB 04/12/1948 no-showed Tuesday"},
"22-hs-dental-production": {
  "goal_month": 120000, "days_worked": 10, "days_total": 20, "produced": 52000, "scheduled_remaining": 55000,
  "due_count": 180, "scheduled_count": 117, "deposits_by_payer": {"Delta Dental": 38000, "Cash/self-pay": 21000, "Medicaid": 9000}},
"23-hs-chiro-wellness": {
  "plans": [{"visits_prescribed": 12, "visits_done": 12, "status": "complete"}, {"visits_prescribed": 12, "visits_done": 4, "status": "inactive"},
            {"visits_prescribed": 8, "visits_done": 5, "status": "inactive"}, {"visits_prescribed": 10, "visits_done": 10, "status": "complete"},
            {"visits_prescribed": 12, "visits_done": 6, "status": "active"}],
  "hour_fill": {"8": 95, "9": 88, "12": 35, "17": 92}},
"24-hs-spa-bathhouse-yield": {
  "dates": ["2027-04-10", "2027-02-02"], "base_price": {"Traditional bath": 60, "Massage 60": 110},
  "revenue": 18400, "rooms": 8, "open_hours": 70,
  "sold": [{"amount": 120}, {"amount": 250}, {"amount": 80}], "redeemed": [{"amount": 120}, {"amount": 50}]},
"25-hs-salon-chair-utilization": {
  "visits_by_client": {"Ava": ["2026-08-01", "2026-09-05", "2026-10-08"], "Ben": ["2026-06-01", "2026-07-02"],
                       "Cara": ["2026-10-20", "2026-11-22"], "Dee": ["2026-07-10", "2026-08-12"]},
  "today": "2026-12-02",
  "contacts": [{"name": "Ben", "sms_consent": True}, {"name": "Dee", "sms_consent": False}, {"name": "Ava", "sms_consent": True, "opted_out": True}],
  "capacity_hours": {"Jess": 36, "Mo": 30}, "booked_hours": {"Jess": 31, "Mo": 18}},
"26-hs-real-estate-guard": {
  "contract_date": "2026-11-20", "terms": {"inspection": 10, "appraisal": 21, "financing": 30, "closing": 45}, "today": "2026-11-28",
  "listing_bad": "Quiet lake home in an exclusive neighborhood, perfect for retirees. No kids please.",
  "listing_good": "3-bed lake home with 120 ft of frontage, covered dock and updated kitchen.",
  "my_dom": {"12 Cove Ln": 95, "40 Ridge Rd": 30}, "market_dom": [40, 52, 61, 48, 55]},
"27-hs-hvac-plumbing-capacity": {
  "base_calls_per_day": 10, "highs": [88, 96, 99, 101, 92, 85, 84], "lows": [70, 74, 76, 78, 72, 68, 66], "techs": 3,
  "customers": [{"name": "Hill", "has_agreement": False, "spend_24mo": 2400, "equipment_age": 14},
                {"name": "Ortiz", "has_agreement": True, "spend_24mo": 3000, "equipment_age": 12},
                {"name": "Pope", "has_agreement": False, "spend_24mo": 300, "equipment_age": 3}]},
"28-hs-contractor-job-control": {
  "estimate": {"materials": 18000, "labor": 14000, "subs": 6000}, "actual": {"materials": 19800, "labor": 15500, "subs": 6000},
  "last_work_dates": {"J-201": "2026-10-01", "J-202": "2026-11-20"}, "notice_days": 75, "today": "2026-12-02"},
"29-hs-lawn-pest-routes": {
  "stops": [{"name": "A", "lat": 34.50, "lon": -93.05}, {"name": "B", "lat": 34.51, "lon": -93.06}, {"name": "C", "lat": 34.52, "lon": -93.05},
            {"name": "D", "lat": 34.42, "lon": -93.18}, {"name": "E", "lat": 34.41, "lon": -93.19}, {"name": "F", "lat": 34.43, "lon": -93.17}],
  "records": [{"date": "2026-11-02", "applicator_license": "AR-123", "product": "Bifen", "epa_reg_no": "279-3206", "rate": "1 oz/gal", "site": "12 Oak", "target_pest": "ants"},
              {"date": "2026-11-03", "applicator_license": "", "product": "Bifen", "epa_reg_no": "", "rate": "1 oz/gal", "site": "40 Elm", "target_pest": "ants"}]},
"30-hs-auto-repair-metrics": {
  "orders": [{"tech": "Ray", "labor_sales": 600, "billed_hours": 5, "parts_sales": 900, "parts_cost": 540, "comeback": False},
             {"tech": "Ray", "labor_sales": 240, "billed_hours": 2, "parts_sales": 300, "parts_cost": 190, "comeback": True},
             {"tech": "Lu", "labor_sales": 720, "billed_hours": 6, "parts_sales": 400, "parts_cost": 230, "comeback": False}],
  "labor_sales": 1560, "hours_clocked": 16},
"31-hs-tourist-retail": {
  "avg_sales_by_hour": {"10": 120, "12": 260, "14": 300, "16": 180}, "day": "2027-04-10",
  "units_sold": {"QUARTZ-S": 45, "SOAP-L": 6}, "units_received": {"QUARTZ-S": 60, "SOAP-L": 48},
  "consignment": [{"consignor": "Ella", "item": "print", "price": 120}, {"consignor": "Ella", "item": "mug", "price": 30}, {"consignor": "Tom", "item": "bowl", "price": 85}],
  "listing": "Genuine Arkansas quartz point - natural crystal that heals stress."},
"32-hs-marina-fleet": {
  "dates": ["2027-07-03", "2027-02-02"], "base_price": 300, "wind_mph": 24, "thunder_pct": 20,
  "boats": [{"boat": "Pontoon 1", "engine_hours": 412, "last_service_hours": 300}, {"boat": "Pontoon 2", "engine_hours": 150, "last_service_hours": 100}]},
"33-hs-senior-care-census": {
  "occupied": 41, "licensed_beds": 48,
  "shifts": [{"caregiver": "C1", "hours": 36}, {"caregiver": "C1", "hours": 12}, {"caregiver": "C2", "hours": 38}],
  "sources": {"Hospital A": {"inquiries": 20, "tours": 8, "move_ins": 2}, "Website": {"inquiries": 40, "tours": 10, "move_ins": 4},
              "Family referral": {"inquiries": 6, "tours": 5, "move_ins": 3}}},
"34-hs-law-firm-trust": {
  "bank_balance": 84210.55, "trust_ledger_balance": 84210.55,
  "client_ledgers": {"Smith": 40000.00, "Lane": 44310.55, "Ortiz": -100.00},
  "trigger_date": "2026-12-04", "rules": {"answer due": {"days": 30, "business": False}, "response to motion": {"days": 14, "business": True}},
  "holidays": ["2026-12-24", "2026-12-25"], "new_parties": ["Lane, Robert", "Acme LLC"], "existing_parties": ["Robert Lane", "Lane Robert", "Ozark Bank"]},
"35-hs-cpa-close-board": {
  "clients": [{"name": "Taco Shack", "days_since_bank_sync": 1, "uncategorized": 8, "missing_w9": 0, "unreconciled_accounts": 0, "docs_requested_open": 0},
              {"name": "Lake Rentals LLC", "days_since_bank_sync": 20, "uncategorized": 140, "missing_w9": 2, "unreconciled_accounts": 2, "docs_requested_open": 1},
              {"name": "Spa Row", "days_since_bank_sync": 3, "uncategorized": 30, "missing_w9": 1, "unreconciled_accounts": 0, "docs_requested_open": 0}],
  "season": {"returns_expected": 400, "hours_per_return": 3, "staff": 4, "weeks": 12}},
"36-hs-fitness-churn": {
  "members": [{"name": "Kay", "visits_last_4w": 1, "visits_prior_4w": 10, "failed_payments": 0, "tenure_months": 14},
              {"name": "Lou", "visits_last_4w": 9, "visits_prior_4w": 10, "failed_payments": 0, "tenure_months": 20},
              {"name": "Max", "visits_last_4w": 0, "visits_prior_4w": 3, "failed_payments": 1, "tenure_months": 2}],
  "contacts": [{"name": "Kay", "sms_consent": True}, {"name": "Max", "sms_consent": False}],
  "classes": [{"name": "6am HIIT", "capacity": 20, "avg_attendance": 19}, {"name": "2pm Yoga", "capacity": 20, "avg_attendance": 5}]},
"37-hs-gym-trainer-ops": {
  "today": "2026-12-03",
  "packages": [
    {"client": "Ana", "trainer": "Cole", "sessions_bought": 12, "sessions_used": 11, "expires": "2027-02-01", "price": 720},
    {"client": "Bo", "trainer": "Cole", "sessions_bought": 10, "sessions_used": 4, "expires": "2026-12-12", "price": 650},
    {"client": "Cy", "trainer": "Dani", "sessions_bought": 20, "sessions_used": 8, "expires": "2027-04-01", "price": 1100}],
  "sessions": [
    {"trainer": "Cole", "client": "Ana", "hours": 1, "price": 60}, {"trainer": "Cole", "client": "Bo", "hours": 1, "price": 65},
    {"trainer": "Dani", "client": "Cy", "hours": 1, "price": 55}, {"trainer": "Dani", "client": "Cy", "hours": 1, "price": 55}],
  "comp": {"Cole": {"type": "per_session", "rate": 30}, "Dani": {"type": "split", "rate": 0.6}},
  "available_hours": {"Cole": 20, "Dani": 10},
  "clients": [{"client": "Ana", "scheduled_4w": 8, "attended_4w": 8}, {"client": "Bo", "scheduled_4w": 8, "attended_4w": 4}],
  "log": [
    {"client": "Ana", "exercise": "Goblet squat", "weight": 40, "target_reps": [8, 12], "reps": [12, 12, 12]},
    {"client": "Bo", "exercise": "DB bench", "weight": 30, "target_reps": [8, 12], "reps": [9, 7, 6], "upper_body": True},
    {"client": "Cy", "exercise": "Deadlift", "weight": 135, "target_reps": [5, 8], "reps": [8, 8, 8], "pain_reported": True}],
  "leads": [
    {"source": "Instagram", "booked_trial": True, "showed": True, "joined": False},
    {"source": "Instagram", "booked_trial": False, "showed": False, "joined": False},
    {"source": "Member referral", "booked_trial": True, "showed": True, "joined": True},
    {"source": "Member referral", "booked_trial": True, "showed": True, "joined": True},
    {"source": "Google", "booked_trial": True, "showed": False, "joined": False}]},
}

EVALS_HS = {
"17-hs-restaurant-prime-cost": '''from datetime import date
from openworks.hotsprings import restaurant as e

def plan():
    f = e.covers_forecast({int(k): v for k, v in D["avg_covers_by_weekday"].items()}, date.fromisoformat(D["start"]))
    return f, {r["date"]: r["forecast"] for r in f}

def test_derby_saturday_is_busiest():
    _, m = plan()
    assert max(m, key=m.get) == "2027-04-10"
    assert m["2027-04-10"] > 2 * D["avg_covers_by_weekday"]["5"]

def test_order_draft_nets_out_on_hand():
    f, _ = plan()
    o = e.prep_pars(f, D["usage_per_cover"], D["on_hand"])
    total = sum(r["forecast"] for r in f)
    assert o["buns"] == __import__("math").ceil(total * 0.5 * 1.1 - 80)

def test_prime_cost():
    p = e.prime_cost(**D["last_week"])
    assert p["prime_cost_pct"] == 62.0
''',
"18-hs-str-revenue-compliance": '''from openworks.hotsprings import str_host as e

def test_derby_underpriced_flagged_booked_skipped():
    g = {x["date"]: x for x in e.pricing_gaps(D["my_rates"], D["comp_median"], set(D["booked"]))}
    assert g["2027-04-10"]["action"] == "raise" and "2027-04-11" not in g

def test_january_overpriced_lowered():
    g = {x["date"]: x for x in e.pricing_gaps(D["my_rates"], D["comp_median"], set(D["booked"]))}
    assert g["2027-01-26"]["action"] == "lower"

def test_owner_statement_flags_missing_deposit():
    s = e.owner_statement(D["payouts"], D["deposits"], D["mgmt_fee_pct"], D["cleaning"])
    assert not s["ready"] and s["unmatched_payouts"][0]["booking"] == "B3"

def test_license_and_fair_housing():
    assert e.license_fee(D["max_occupancy"]) == 400
    assert e.compliance_due(D["license_expires"], D["today"])["renew_now"]
    assert not e.listing_lint(D["listing"])["ok"]
''',
"19-hs-lodging-pickup": '''from openworks.hotsprings import lodging as e

def test_pace_recommendations():
    p = {x["date"]: x for x in e.pace(D["on_books"], D["last_year"], D["rooms"])}
    assert "raise rate floor" in p["2027-04-09"]["recommendation"]
    assert "behind last year" in p["2027-04-10"]["recommendation"]
    assert "discount" in p["2027-01-26"]["recommendation"]

def test_housekeeping():
    assert e.housekeeping(D["departures"], D["stayovers"])["housekeepers"] == 2

def test_group_block_release():
    g = e.group_block(10, ["2027-04-09", "2027-04-10"], 189)
    assert g["release_date"] == "2027-03-19" and "draft" in g["status"]
''',
"20-hs-bar-beverage": '''from openworks.hotsprings import bar as e
from openworks.platform.calendar import day_index
from datetime import date

def test_worst_leak_first():
    v = e.pour_variance(D["items"])
    assert v[0]["sku"] == "WELL-VODKA" and v[0]["flag"]

def test_event_order_scales_with_derby():
    idx = day_index(date.fromisoformat(D["event_date"]))[0]
    o = e.event_order(D["base_units_per_day"], idx, D["on_hand"], D["case"])
    assert o["LAGER-KEG"] >= 3

def test_promo_lint():
    assert not e.promo_lint(D["promos"][0])["ok"] and e.promo_lint(D["promos"][1])["ok"]
''',
"21-hs-medical-practice": '''from openworks.hotsprings import medical as e
from openworks.platform.compliance import phi_guard

def test_refuses_phi_text_and_fields():
    assert not phi_guard(D["bad_input"])["ok"]
    assert not e.check([{"weekday": "Tue", "patient_name": "x"}])["ok"]
    assert e.check(D["days"] + D["ar_rows"])["ok"]

def test_tuesday_no_shows():
    f = e.fill_and_noshow(D["days"])
    assert f["Tue"]["no_show_pct"] > f["Thu"]["no_show_pct"]

def test_ar_over_60():
    a = e.ar_by_payer(D["ar_rows"])
    assert a["BCBS"]["pct_over_60"] == 30.0
''',
"22-hs-dental-production": '''from openworks.hotsprings import dental as e

def test_off_track_and_needed_per_day():
    p = e.production_tracker(D["goal_month"], D["days_worked"], D["days_total"], D["produced"], D["scheduled_remaining"])
    assert not p["on_track"] and p["gap"] == 13000 and p["needed_per_remaining_day"] == 1300

def test_recall_and_mix():
    assert e.recall_gap(0, D["due_count"], D["scheduled_count"])["reappointment_pct"] == 65.0
    assert list(e.payer_mix(D["deposits_by_payer"]))[0] == "Delta Dental"
''',
"23-hs-chiro-wellness": '''from openworks.hotsprings import chiro as e

def test_completion_and_dropout_point():
    r = e.plan_completion(D["plans"])
    assert r["completion_pct"] == 40.0 and r["avg_visit_at_dropout"] == 4.5

def test_template():
    t = e.template_change({int(k): v for k, v in D["hour_fill"].items()})
    assert 12 in t["consolidate"] and 8 in t["open_more"]
''',
"24-hs-spa-bathhouse-yield": '''from openworks.hotsprings import spa as e

def test_derby_up_february_down_capped():
    p = {x["date"]: x for x in e.yield_plan(D["dates"], D["base_price"])}
    hi, lo = p["2027-04-10"]["prices"]["Massage 60"], p["2027-02-02"]["prices"]["Massage 60"]
    assert lo < 110 < hi <= 110 * 1.15 + 5
    assert p["2027-02-02"]["offer_locals_package"]

def test_revpath_and_gift_cards():
    assert e.revpath(D["revenue"], D["rooms"], D["open_hours"]) == 32.86
    assert e.gift_card_liability(D["sold"], D["redeemed"])["outstanding"] == 280
''',
"25-hs-salon-chair-utilization": '''from openworks.hotsprings import salon as e

def test_overdue_and_consent():
    iv = e.rebook_interval(D["visits_by_client"])
    od = e.overdue_clients(D["visits_by_client"], D["today"], iv)
    assert set(od) == {"Ava", "Ben", "Dee"}
    assert e.fill_offer_list(od, D["contacts"], 14) == ["Ben"]
    assert e.fill_offer_list(od, D["contacts"], 22) == []

def test_empty_chairs():
    assert e.empty_chair_hours(D["capacity_hours"], D["booked_hours"])["Mo"] == 12
''',
"26-hs-real-estate-guard": '''from openworks.hotsprings import realestate as e

def test_deadlines():
    d = {x["item"]: x for x in e.deadlines(D["contract_date"], D["terms"], D["today"])}
    assert d["inspection"]["status"] == "due soon" and d["closing"]["status"] == "ok"

def test_fair_housing():
    assert len(e.listing_check(D["listing_bad"])["flagged"]) >= 3
    assert e.listing_check(D["listing_good"])["ok"]

def test_dom_flag():
    r = e.dom_vs_market(D["my_dom"], D["market_dom"])
    assert r["listings"]["12 Cove Ln"]["review_price"] and not r["listings"]["40 Ridge Rd"]["review_price"]
''',
"27-hs-hvac-plumbing-capacity": '''from openworks.hotsprings import hvac as e

def test_heat_wave_over_capacity():
    f = e.call_forecast(D["base_calls_per_day"], D["highs"], D["lows"])
    a = e.capacity_alert(f, D["techs"])
    assert 3 in a["over_days"] and "pause" in a["ad_advice"]

def test_agreement_targets():
    t = e.renewal_targets(D["customers"])
    assert t[0]["name"] == "Hill" and all(not c["has_agreement"] for c in t)

def test_margin_check():
    assert not e.margin_check(400, 150, 3)["ok"]
''',
"28-hs-contractor-job-control": '''from openworks.hotsprings import contractor as e

def test_variance():
    v = e.job_variance(D["estimate"], D["actual"])
    assert v["over_budget"] and v["total_variance"] == 3300

def test_lien_sorted_soonest_first():
    t = e.lien_tracker(D["last_work_dates"], D["notice_days"], D["today"])
    assert t[0]["job"] == "J-201" and t[0]["days_left"] == 13   # Oct 1 + 75 days = Dec 15

def test_change_order_is_draft():
    c = e.change_order("J-201", "Add can lights", 400, 4, 85)
    assert c["total"] == 888.0 and "draft" in c["status"]
''',
"29-hs-lawn-pest-routes": '''from openworks.hotsprings import lawn as e

def test_two_clean_routes():
    r = [set(g) for g in e.cluster_routes(D["stops"], 2)]
    assert {"A", "B", "C"} in r and {"D", "E", "F"} in r

def test_record_missing_fields():
    issues = e.application_record_check(D["records"])
    assert issues == [{"index": 1, "missing": ["applicator_license", "epa_reg_no"]}]
''',
"30-hs-auto-repair-metrics": '''from openworks.hotsprings import auto as e

def test_metrics():
    m = e.ro_metrics(D["orders"])
    assert m["by_tech"]["Ray"]["comeback_pct"] == 50.0 and m["by_tech"]["Lu"]["comeback_pct"] == 0
    assert m["parts_margin_pct"] == 40.0   # (1600-960)/1600
    assert e.effective_labor_rate(D["labor_sales"], D["hours_clocked"]) == 97.5
''',
"31-hs-tourist-retail": '''from openworks.hotsprings import retail as e

def test_derby_staffing_higher():
    s = e.staffing({int(k): v for k, v in D["avg_sales_by_hour"].items()}, D["day"])
    assert s["staff_by_hour"][14] >= 4

def test_sell_through_and_consignment():
    st = e.sell_through(D["units_sold"], D["units_received"])
    assert st["QUARTZ-S"] == 75.0 and st["SOAP-L"] == 12.5
    assert e.consignment_settlement(D["consignment"]) == {"Ella": 90.0, "Tom": 51.0}

def test_claims_flagged():
    assert not e.listing_claims_check(D["listing"])["ok"]
''',
"32-hs-marina-fleet": '''from openworks.hotsprings import marina as e

def test_weather_cancel_and_maintenance():
    assert e.weather_call(D["wind_mph"], D["thunder_pct"])["decision"] == "cancel/reschedule"
    assert e.maintenance_due(D["boats"]) == ["Pontoon 1"]

def test_july_4th_weekend_priced_up_feb_down():
    p = {x["date"]: x["price"] for x in e.pricing(D["dates"], D["base_price"])}
    assert p["2027-07-03"] > 300 > p["2027-02-02"]
''',
"33-hs-senior-care-census": '''from openworks.hotsprings import seniorcare as e

def test_census_overtime_referrals():
    assert e.occupancy(D["occupied"], D["licensed_beds"]) == 85.4
    assert e.overtime(D["shifts"]) == {"C1": 8.0}
    f = e.referral_funnel(D["sources"])
    assert f["Family referral"]["move_in_rate"] == 50.0
''',
"34-hs-law-firm-trust": '''from openworks.hotsprings import law as e

def test_negative_client_ledger_blocks_reconciliation():
    r = e.three_way(D["bank_balance"], D["trust_ledger_balance"], D["client_ledgers"])
    assert not r["reconciled"] and r["negative_client_balances"] == ["Ortiz"]

def test_business_days_skip_holidays():
    c = e.deadline_calendar(D["trigger_date"], D["rules"], set(D["holidays"]))
    assert c["response to motion"] == "2026-12-28" and c["answer due"] == "2027-01-03"

def test_conflict():
    assert e.conflict_check(D["new_parties"], D["existing_parties"]) == ["Lane Robert"]
''',
"35-hs-cpa-close-board": '''from openworks.hotsprings import cpa as e

def test_board_worst_first():
    b = e.board(D["clients"])
    assert b[0]["client"] == "Lake Rentals LLC" and b[0]["status"] == "blocked"
    assert b[-1]["status"] == "ready"

def test_doc_request_and_capacity():
    r = e.doc_request(D["clients"][1])
    assert any("W-9" in a for a in r["asks"]) and "draft" in r["status"]
    assert e.season_capacity(**D["season"])["extra_staff_needed"] == 0
''',
"36-hs-fitness-churn": '''from openworks.hotsprings import fitness as e

def test_at_risk_and_consent():
    r = e.at_risk(D["members"], D["contacts"], 10)
    names = [m["name"] for m in r]
    assert "Lou" not in names and set(names) == {"Kay", "Max"}
    assert {m["name"]: m["can_text"] for m in r} == {"Kay": True, "Max": False}

def test_class_actions():
    c = {x["class"]: x["action"] for x in e.class_fill(D["classes"])}
    assert c == {"6am HIIT": "add a session", "2pm Yoga": "move/merge"}
''',
"37-hs-gym-trainer-ops": '''from openworks.hotsprings import trainer as e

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
''',
}
