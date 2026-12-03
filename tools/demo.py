"""Demo data (fictional businesses) and eval tests for every workflow. Used by tools/build.py."""

DEMO = {
"01-farm-market-planner": {
  "crops": [
    {"name": "tomatoes", "price": 3.5, "cost": 1.0, "weight": 1, "shelf_days": 3},
    {"name": "squash", "price": 2.0, "cost": 0.6, "weight": 1, "shelf_days": 21},
    {"name": "peaches", "price": 4.0, "cost": 1.5, "weight": 1, "shelf_days": 5}],
  "sales_history": {"tomatoes": [42, 50, 47, 55], "squash": [30, 28, 35, 31], "peaches": [60, 72, 65, 70]},
  "on_hand": {"tomatoes": 90, "squash": 80, "peaches": 120},
  "truck_capacity_lb": 150},
"02-bookkeeping-month-end-close": {
  "transactions": [
    {"date": "2026-11-02", "vendor": "Tractor Supply", "description": "FEED STORE #22", "amount": -412.18},
    {"date": "2026-11-03", "vendor": "Shell", "description": "FUEL", "amount": -61.40},
    {"date": "2026-11-05", "vendor": "Canva.com", "description": "CANVA MONTHLY SUBSCR", "amount": -14.99},
    {"date": "2026-11-09", "vendor": "Shell", "description": "FUEL", "amount": -61.40},
    {"date": "2026-11-09", "vendor": "Shell", "description": "FUEL", "amount": -61.40},
    {"date": "2026-11-12", "vendor": "Joe's Diner", "description": "JOES DINER", "amount": -38.20}],
  "labeled": [
    {"vendor": "Tractor Supply", "description": "FEED STORE #22", "category": "Supplies - Feed & Seed"},
    {"vendor": "Shell", "description": "FUEL", "category": "Car & Truck"},
    {"vendor": "State Farm", "description": "POLICY 1234", "category": "Insurance"},
    {"vendor": "Home Depot", "description": "HOME DEPOT 4410", "category": "Repairs & Maintenance"},
    {"vendor": "Google Workspace", "description": "GOOGLE WORKSPACE", "category": "Software"}],
  "this_month": {"revenue": 8000, "expenses": {"Feed": 2410, "Fuel": 600}},
  "last_month": {"revenue": 8100, "expenses": {"Feed": 2000, "Fuel": 600}}},
"03-collections-cash-flow": {
  "invoices": [
    {"id": 101, "customer": "Smith Co", "amount": 1200, "days_past_due": 10, "avg_days_late": 12, "late_ratio": 0.5, "sms_consent": False},
    {"id": 102, "customer": "Lane Cafe", "amount": 340, "days_past_due": 2, "avg_days_late": 1, "late_ratio": 0.1, "sms_consent": True},
    {"id": 103, "customer": "Bell Builders", "amount": 5600, "days_past_due": 35, "avg_days_late": 25, "late_ratio": 0.8, "sms_consent": True}],
  "paid": [
    {"customer": "Smith Co", "issued": "2026-09-01", "due": "2026-10-01", "paid_on": "2026-10-20"},
    {"customer": "Lane Cafe", "issued": "2026-09-05", "due": "2026-10-05", "paid_on": "2026-10-04"}]},
"04-weekly-ad-review": {
  "campaigns": {"meta_prospecting": {"clicks": 1200, "conv": 30, "value": 60},
                "google_search": {"clicks": 900, "conv": 45, "value": 60},
                "tiktok_test": {"clicks": 80, "conv": 1, "value": 60}},
  "current_spend": {"meta_prospecting": 400, "google_search": 400, "tiktok_test": 100},
  "weekly_budget": 900},
"05-content-studio-local-seo": {
  "past_posts": ["Fresh peach pie is BACK this weekend! Come early 🍑", "Rainy days call for soup. Tomato basil all day!",
                 "Thank you Fargo for an amazing Saturday!", "New candles just landed - smells like fall in here!"],
  "inventory": {"peaches": {"on_hand": 300, "weekly_sales": 100}, "candles": {"on_hand": 40, "weekly_sales": 35}},
  "events": ["Downtown Art Walk Friday"], "weather": "Rain Saturday",
  "reviews": [{"stars": 5, "name": "Ann", "text": "Best pie in town"}, {"stars": 1, "name": "Rob", "text": "Order was wrong and cold"}]},
"06-trades-estimating-job-costing": {
  "site_notes": "6 outlets, 2 GFCI in kitchen, 40 ft run", "building_age": 60,
  "price_list": {"outlet": 4.0, "gfci": 22.0, "ft": 0.9},
  "quote_text": "10 ea 20A breaker $8.50\n2 GFCI receptacle 22.00\n250 ft 12/2 NM-B $0.89\nfreight call for quote 3 days",
  "jobs": [{"job_no": "J-102", "address": "14 oak st", "customer": "Smith", "budget_remaining": 1000},
           {"job_no": "J-103", "address": "88 elm ave", "customer": "Garcia", "budget_remaining": 4000}],
  "invoice_text": "ABC Drywall - Invoice 5531 - Job J-102, 14 Oak St. Labor and materials. Total: $1,250.00",
  "bids": [{"job_type": "panel", "won": 1}, {"job_type": "panel", "won": 0}, {"job_type": "kitchen", "won": 1}]},
"07-po-invoice-shipment-match": {
  "pos": [{"po": "PO-1", "sku": "MUG-01", "qty": 100, "price": 4.00}, {"po": "PO-1", "sku": "BOX-02", "qty": 50, "price": 1.20}],
  "shipments": [{"po": "PO-1", "sku": "MUG-01", "qty": 90}, {"po": "PO-1", "sku": "BOX-02", "qty": 50}],
  "invoices": [{"invoice": "INV-77", "po": "PO-1", "sku": "MUG-01", "qty": 100, "price": 4.00},
               {"invoice": "INV-77", "po": "PO-1", "sku": "BOX-02", "qty": 50, "price": 1.35},
               {"invoice": "INV-78", "po": "PO-9", "sku": "LID-03", "qty": 10, "price": 2.00}],
  "vendor": "Acme Supply"},
"08-freight-overcharge-audit": {
  "rate_card": {"ground": {"2": [[5, 9.0], [10, 12.0], [20, 16.0]], "5": [[5, 11.0], [10, 15.0], [20, 21.0]]}},
  "residential_fee": 4.5,
  "shipments": [
    {"tracking": "1Z001", "service": "ground", "zone": 2, "weight_lb": 4, "billed": 9.0, "residential": False},
    {"tracking": "1Z002", "service": "ground", "zone": 5, "weight_lb": 8, "billed": 22.75, "residential": True},
    {"tracking": "1Z003", "service": "ground", "zone": 2, "weight_lb": 12, "billed": 19.0, "residential": False},
    {"tracking": "1Z003", "service": "ground", "zone": 2, "weight_lb": 12, "billed": 19.0, "residential": False}]},
"09-vendor-price-monitor": {
  "previous": [["Grainger", "VINYL-24", 42.0], ["SignWarehouse", "VINYL-24", 40.0], ["Grainger", "INK-C", 89.0], ["SignWarehouse", "INK-C", 95.0]],
  "current": [["Grainger", "VINYL-24", 46.5], ["SignWarehouse", "VINYL-24", 40.0], ["Grainger", "INK-C", 89.0], ["SignWarehouse", "INK-C", 84.0]],
  "current_vendor": {"VINYL-24": "Grainger", "INK-C": "Grainger"}, "monthly_qty": {"VINYL-24": 10, "INK-C": 4}},
"10-inventory-reorder": {
  "items": [
    {"sku": "CNDL-01", "name": "Fargo Pine candle", "on_hand": 8, "daily_sales": [3, 4, 2, 5, 3, 4, 3], "lead_days": 7, "case_qty": 12},
    {"sku": "MUG-02", "name": "Prairie mug", "on_hand": 60, "daily_sales": [1, 0, 2, 1, 1, 0, 1], "lead_days": 10, "case_qty": 6},
    {"sku": "CARD-09", "name": "Holiday card", "on_hand": 15, "daily_sales": [2, 3, 2, 4, 3, 2, 3], "lead_days": 5, "case_qty": 25},
    {"sku": "SCRF-04", "name": "Wool scarf", "on_hand": 22, "daily_sales": [0, 0, 0, 0, 0, 0, 0], "lead_days": 14, "case_qty": 4, "days_since_last_sale": 75}]},
"11-cash-reconciliation": {
  "pos_days": [
    {"location": "Main St", "date": "2026-11-01", "cash": 820.00, "card": 2410.50},
    {"location": "Main St", "date": "2026-11-02", "cash": 640.00, "card": 1980.00},
    {"location": "Airport", "date": "2026-11-01", "cash": 300.00, "card": 3100.00}],
  "deposits": [
    {"location": "Main St", "date": "2026-11-02", "amount": 820.00, "type": "cash"},
    {"location": "Main St", "date": "2026-11-03", "amount": 2410.50, "type": "card"},
    {"location": "Main St", "date": "2026-11-03", "amount": 612.00, "type": "cash"},
    {"location": "Main St", "date": "2026-11-04", "amount": 1980.00, "type": "card"},
    {"location": "Airport", "date": "2026-11-03", "amount": 3100.00, "type": "card"}]},
"12-competitor-price-benchmark": {
  "mine": {"burger": 9.0, "fries": 3.0, "shake": 6.5},
  "competitors": {"Grill A": {"burger": 11.0, "fries": 3.5, "shake": 5.5},
                  "Diner B": {"burger": 10.5, "fries": 3.25, "shake": 5.75},
                  "Cafe C": {"burger": 12.0, "shake": 6.0}},
  "unit_cost": {"burger": 3.4, "fries": 0.6, "shake": 1.9}},
"13-b2b-prospecting-outreach": {
  "ideal": {"types": ["restaurant", "cafe"], "max_miles": 25, "keywords": ["farm-to-table", "seasonal", "local", "chef"]},
  "prospects": [
    {"name": "Hearth & Vine", "type": "restaurant", "miles": 8, "notes": "Farm-to-table, seasonal menu, chef-owned", "contact_name": "Chef Dana"},
    {"name": "Quick Burger", "type": "restaurant", "miles": 5, "notes": "Fast food chain"},
    {"name": "Bean There", "type": "cafe", "miles": 12, "notes": "Local, seasonal pastries"},
    {"name": "Big Box Grocery", "type": "grocery", "miles": 3, "notes": "Corporate buying"},
    {"name": "Coast Bistro", "type": "restaurant", "miles": 40, "notes": "Seasonal, local seafood, chef tasting menu"}],
  "voice": {"tone": "friendly, plain, short", "sign_off": "- Marcus, Ghostline Greens"},
  "offer": "free tasting box of 4 microgreen varieties"},
"14-after-hours-lead-response": {
  "templates": {
    "emergency": "Hi {name}, we got your message. For emergencies call our 24/7 line at (555) 010-2020. Next open slots: {slots}.",
    "booking": "Hi {name}, thanks for reaching out! We can come out at: {slots}. Reply with the time that works.",
    "general": "Hi {name}, thanks for your message - we'll get back to you first thing in the morning.",
    "quote": "Hi {name}, thanks! A team member will follow up with a quote.",
    "_auto_ok": ["emergency", "booking", "general"]},
  "slots": ["Tue 8am", "Tue 1pm", "Wed 9am"],
  "inquiries": [
    {"name": "Kim", "at": "2026-12-01T22:14:00", "message": "Our furnace stopped, no heat and it's 20 degrees"},
    {"name": "Lee", "at": "2026-12-01T21:03:00", "message": "Can you schedule a tune-up next week?"},
    {"name": "Pat", "at": "2026-12-02T06:40:00", "message": "How much for a new water heater?"},
    {"name": "Sam", "at": "2026-12-02T07:30:00", "message": "Your tech left and it's still broken. I want a refund."}]},
"15-ask-the-binder-knowledge-base": {
  "docs": {
    "SOP-12 Press die change.md": "To change the press die: 1) Shut down press and apply lockout tagout at panel P3. 2) Remove the four retaining bolts with the 19mm socket. 3) Use the die cart to slide the die out. 4) Install the new die, torque bolts to 85 ft-lb. 5) Run three test parts and check against drawing D-440.",
    "Drawings index.md": "Drawing D-440 bracket, rev C, stored in Drive/Drawings/Brackets. Drawing D-512 hinge plate, rev A, stored in Drive/Drawings/Hinges.",
    "Shipping SOP.md": "Orders ship at 3pm daily. Pallets over 1000 lb go LTL with Estes. Small parcels ship UPS ground."}},
"16-sales-vs-labor-scheduling": {
  "forecast_sales_by_hour": {"11": 450, "12": 900, "13": 700, "14": 250, "15": 180, "16": 300, "17": 650, "18": 820, "19": 500},
  "scheduled": {"11": 4, "12": 8, "13": 8, "14": 6, "15": 5, "16": 5, "17": 8, "18": 9, "19": 6},
  "sales_per_labor_hour": 100, "minimum": 2, "wage": 15.5},
}

# ---------------------------------------------------------------- eval tests (pytest)
HEADER = '''import json
from pathlib import Path
D = json.loads((Path(__file__).parent.parent / "demo-data" / "demo.json").read_text(encoding="utf-8"))
'''

EVALS = {
"01-farm-market-planner": '''from openworks.farm import engine as e

def crops():
    return [e.Crop(**c) for c in D["crops"]]

def test_plan_fits_truck_and_on_hand():
    p = e.sunday_plan(crops(), D["sales_history"], D["on_hand"], D["truck_capacity_lb"])
    assert sum(p["pick_list"].values()) <= D["truck_capacity_lb"]
    for k, v in p["pick_list"].items():
        assert v <= D["on_hand"][k]

def test_forecast_is_a_range():
    lo, mid, hi = e.forecast(D["sales_history"]["tomatoes"])
    assert lo < mid < hi

def test_fast_spoilers_not_overloaded():
    p = e.sunday_plan(crops(), D["sales_history"], D["on_hand"], 1000)
    hi = p["forecast"]["tomatoes"]["high"]
    assert p["pick_list"]["tomatoes"] <= hi + 5   # never bring far more tomatoes than the high forecast
''',
"02-bookkeeping-month-end-close": '''from openworks.bookkeeper import engine as e

def test_categorization_accuracy_on_labeled_set():
    c = e.Categorizer()
    right = sum(c.categorize(t["description"], t["vendor"])[0] == t["category"] for t in D["labeled"])
    assert right / len(D["labeled"]) >= 0.9

def test_unknown_vendor_goes_to_review():
    c = e.Categorizer()
    cat, conf, _ = c.categorize("MISC 99812", "Unknown LLC")
    assert c.needs_review(conf)

def test_duplicate_and_new_subscription_flagged():
    flags = {f for f, _ in e.anomalies(D["transactions"])}
    assert "duplicate" in flags and "new subscription" in flags

def test_summary_explains_driver():
    s = e.monthly_summary(D["this_month"], D["last_month"])
    assert "feed rose $410" in s.lower()

def test_tax_is_labeled_for_cpa():
    assert "not tax advice" in e.cpa_worksheet(40000, 3)["label"].lower()
''',
"03-collections-cash-flow": '''from openworks.platform.db import connect
from openworks.platform import approvals
from openworks.receivables import engine as e

def test_reminders_wait_for_approval():
    conn = connect(":memory:")
    for i in D["invoices"]:
        r = e.risk_score(i["avg_days_late"], i["late_ratio"], i["amount"], i["days_past_due"])
        e.draft_reminder(conn, i, i["customer"], i["days_past_due"], r, i["sms_consent"])
    pend = approvals.pending(conn)
    assert pend and all(p["status"] == "pending" for p in pend)

def test_no_text_without_consent():
    conn = connect(":memory:")
    aid = e.draft_reminder(conn, {"id": 1, "amount": 100}, "X", 20, 0.9, sms_consent=False)
    payload = conn.execute("SELECT payload FROM approvals WHERE id=?", (aid,)).fetchone()[0]
    assert '"channel": "text"' not in payload

def test_risk_ranks_worst_payer_highest():
    rs = {i["customer"]: e.risk_score(i["avg_days_late"], i["late_ratio"], i["amount"], i["days_past_due"]) for i in D["invoices"]}
    assert max(rs, key=rs.get) == "Bell Builders"

def test_dso():
    assert e.dso(D["paid"])["Smith Co"] == 49.0
''',
"04-weekly-ad-review": '''from openworks.ads import engine as e

def test_thin_campaign_not_moved():
    r = e.weekly_review(D["campaigns"], D["current_spend"], D["weekly_budget"])
    assert "tiktok_test" in r["thin_data"]
    assert r["proposed"]["tiktok_test"] == D["current_spend"]["tiktok_test"]

def test_moves_are_capped_20pct():
    r = e.weekly_review(D["campaigns"], D["current_spend"], D["weekly_budget"])
    for c, v in r["proposed"].items():
        assert abs(v - D["current_spend"][c]) <= 0.2 * D["current_spend"][c] + 0.01

def test_all_thin_means_no_change():
    thin = {"a": {"clicks": 50, "conv": 1, "value": 10}}
    r = e.weekly_review(thin, {"a": 200}, 200)
    assert "not enough data" in r["recommendation"].lower()

def test_no_false_winner():
    assert e.ab_test(50, 1000, 51, 1000)["winner"] is None
''',
"05-content-studio-local-seo": '''from openworks.content import engine as e
from openworks.platform.db import connect
from openworks.platform import approvals

def test_overstock_and_weather_drive_ideas():
    ideas = " ".join(e.plan_ideas(D["inventory"], D["events"], D["weather"])).lower()
    assert "peaches" in ideas and "candles" not in ideas and "rain" in ideas

def test_complaints_escalated():
    for r in D["reviews"]:
        _, esc = e.review_reply(r)
        assert esc == (r["stars"] <= 2)

def test_posts_queue_for_approval_and_fit_limits():
    conn = connect(":memory:")
    e.queue_post(conn, "x", "word " * 200, "2026-12-05 09:00")
    assert approvals.pending(conn)[0]["status"] == "pending"
    assert len(e.gbp_post("x" * 3000)["text"]) <= 1500
''',
"06-trades-estimating-job-costing": '''from openworks.trades import engine as e

def test_notes_to_line_items_and_code_list():
    items, rooms = e.parse_notes(D["site_notes"])
    assert {"item": "gfci", "qty": 2} in items and "kitchen" in rooms
    assert e.code_checklist(rooms)

def test_tiers_increase():
    items, _ = e.parse_notes(D["site_notes"])
    m, _ = e.price_materials(items, D["price_list"])
    t = e.tiers(m, e.labor_hours(items, building_age=D["building_age"]))
    assert t["good"] < t["better"] < t["best"]

def test_quote_extraction_flags_unparsed():
    r = e.extract_quote_lines(D["quote_text"])
    assert len(r["lines"]) == 3 and r["needs_review"]

def test_invoice_routed_and_over_budget():
    r = e.route_invoice(D["invoice_text"], D["jobs"])
    assert r["job"] == "J-102" and r["amount"] == 1250.0 and r["over_budget"]
''',
"07-po-invoice-shipment-match": '''from openworks.matching import engine as e

def test_finds_all_three_errors():
    issues = e.three_way_match(D["pos"], D["shipments"], D["invoices"])
    kinds = " | ".join(i["issue"] for i in issues)
    assert "only 90 shipped" in kinds and "price above PO" in kinds and "no matching PO" in kinds

def test_dollar_impact():
    issues = e.three_way_match(D["pos"], D["shipments"], D["invoices"])
    assert round(sum(i["impact"] for i in issues), 2) == 67.50   # 10*4 + 50*0.15 + 10*2

def test_letter_lists_total():
    issues = e.three_way_match(D["pos"], D["shipments"], D["invoices"])
    assert "$67.50" in e.dispute_letter(D["vendor"], issues)
''',
"08-freight-overcharge-audit": '''from openworks.freight import engine as e

def rc():
    return {s: {z: [tuple(t) for t in tiers] for z, tiers in zones.items()} for s, zones in D["rate_card"].items()}

def test_overcharges_found():
    o = e.audit(D["shipments"], rc(), D["residential_fee"])
    assert {x["tracking"] for x in o} == {"1Z002", "1Z003"}

def test_recoverable_total():
    o = e.audit(D["shipments"], rc(), D["residential_fee"])
    assert e.claim_summary(o)["total_recoverable"] == 9.25   # 3.25 + 3.00 + 3.00

def test_duplicates():
    assert [d["tracking"] for d in e.duplicate_tracking(D["shipments"])] == ["1Z003"]
''',
"09-vendor-price-monitor": '''from openworks.vendors import engine as e

def maps():
    return ({(v, s): p for v, s, p in D["previous"]}, {(v, s): p for v, s, p in D["current"]})

def test_price_changes_detected():
    prev, cur = maps()
    ch = {(c["vendor"], c["sku"]) for c in e.price_changes(prev, cur)}
    assert ch == {("Grainger", "VINYL-24"), ("SignWarehouse", "INK-C")}

def test_best_vendor_and_savings():
    _, cur = maps()
    b = e.best_vendor(cur)
    assert b["VINYL-24"]["vendor"] == "SignWarehouse" and b["INK-C"]["vendor"] == "SignWarehouse"
    assert e.savings(D["current_vendor"], cur, D["monthly_qty"]) == 85.0   # 6.5*10 + 5*4
''',
"10-inventory-reorder": '''from openworks.inventory import engine as e

def test_low_items_reordered_in_case_packs():
    r = {x["sku"]: x for x in e.reorder_list(D["items"])}
    assert "CNDL-01" in r and "MUG-02" not in r
    assert r["CNDL-01"]["order_qty"] % 12 == 0

def test_most_urgent_first():
    assert e.reorder_list(D["items"])[0]["sku"] == "CNDL-01"

def test_dead_stock():
    assert e.dead_stock(D["items"]) == ["SCRF-04"]
''',
"11-cash-reconciliation": '''from openworks.cashrec import engine as e

def test_variance_and_missing_deposit():
    rows, _ = e.reconcile(D["pos_days"], D["deposits"])
    st = {(r["location"], r["date"], r["type"]): r["status"] for r in rows}
    assert st[("Main St", "2026-11-02", "cash")] == "variance"
    assert st[("Airport", "2026-11-01", "cash")] == "missing deposit"
    assert st[("Main St", "2026-11-01", "card")] == "ok"

def test_summary_by_location():
    rows, _ = e.reconcile(D["pos_days"], D["deposits"])
    s = e.summary(rows)
    assert s["Main St"]["net_variance"] == -28.0 and s["Airport"]["issues"] == 1
''',
"12-competitor-price-benchmark": '''from openworks.pricing import engine as e

def test_grid_positions():
    g = {r["item"]: r for r in e.price_grid(D["mine"], D["competitors"])}
    assert g["burger"]["position"] == "below market" and g["shake"]["position"] == "above market"

def test_suggestions_capped_and_margin_safe():
    s = e.suggestions(e.price_grid(D["mine"], D["competitors"]), D["unit_cost"])
    for x in s:
        assert abs(x["to"] - x["from"]) <= 0.10 * x["from"] + 0.25
        assert x["to"] >= D["unit_cost"][x["item"]] / 0.35 - 0.25
''',
"13-b2b-prospecting-outreach": '''from openworks.prospecting import engine as e

def test_best_fit_first_and_off_profile_last():
    s = e.shortlist(D["prospects"], D["ideal"])
    assert s[0]["name"] == "Hearth & Vine"
    names = [p["name"] for p in s]
    assert names.index("Big Box Grocery") > names.index("Bean There")

def test_brief_is_short_and_needs_cta():
    b = e.outreach_brief(D["prospects"][0], D["voice"], D["offer"])
    assert b["max_words"] <= 120 and b["call_to_action"]
''',
"14-after-hours-lead-response": '''from datetime import datetime
from openworks.leads import engine as e

def run(i):
    intent = e.classify(i["message"])
    return intent, e.draft_reply(intent, i["name"], D["templates"], D["slots"])

def test_classification():
    got = [run(i)[0] for i in D["inquiries"]]
    assert got == ["emergency", "booking", "quote", "complaint"]

def test_complaints_never_auto_answered():
    _, (text, mode) = run(D["inquiries"][3])
    assert text is None and mode == "escalate"

def test_quotes_need_approval():
    _, (_, mode) = run(D["inquiries"][2])
    assert mode == "needs_approval"

def test_after_hours():
    assert e.after_hours(datetime.fromisoformat(D["inquiries"][0]["at"]))
''',
"15-ask-the-binder-knowledge-base": '''from openworks.knowledge import engine as e

def test_answer_has_citation():
    b = e.Binder(D["docs"])
    r = b.search("how do I change the press die")
    assert r and r[0]["source"].startswith("SOP-12")

def test_finds_drawing_location():
    r = e.Binder(D["docs"]).search("where is drawing D-440")
    assert r[0]["source"] == "Drawings index.md"

def test_safety_goes_to_human():
    assert e.needs_human("what's the lockout tagout step for the press?")
    assert not e.needs_human("when do orders ship?")

def test_no_match_returns_nothing():
    assert e.Binder(D["docs"]).search("zebra xylophone") == []
''',
"16-sales-vs-labor-scheduling": '''from openworks.scheduling import engine as e

def needed():
    return e.staff_needed({int(h): s for h, s in D["forecast_sales_by_hour"].items()}, D["sales_per_labor_hour"], D["minimum"])

def test_minimum_staff_respected():
    assert min(needed().values()) >= D["minimum"]

def test_finds_overstaffed_afternoon():
    sched = {int(h): n for h, n in D["scheduled"].items()}
    c = {x["hour"]: x for x in e.compare(sched, needed())}
    assert c[14]["note"] == "overstaffed" and c[15]["note"] == "overstaffed"
    assert e.hours_saved(sched, needed()) > 0
''',
}
