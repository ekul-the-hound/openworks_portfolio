"""Run one example from each of the six workflows: python demo.py"""
from openworks.platform.db import connect
from openworks.platform import approvals
from openworks.farm import engine as farm
from openworks.bookkeeper import engine as books
from openworks.receivables import engine as coll
from openworks.ads import engine as ads
from openworks.content import engine as content
from openworks.trades import engine as trades

conn = connect(":memory:")

print("\n== 1. Farm ==")
crops = [farm.Crop("tomatoes", 3.5, 1.0, 1, 3), farm.Crop("squash", 2.0, 0.6, 1, 21)]
demand = {"tomatoes": farm.forecast([42, 50, 47, 55]), "squash": farm.forecast([30, 28, 35])}
print("forecast:", demand)
load = farm.optimize_load(crops, demand, {"tomatoes": 80, "squash": 60}, truck_lb=100)
print(farm.weekly_text(load, {"tomatoes": 3.5, "squash": 2.0}))

print("\n== 2. Bookkeeper ==")
cat = books.Categorizer()
print(cat.categorize("FEED STORE #22", "Tractor Supply"))
print(books.monthly_summary({"revenue": 8000, "expenses": {"Feed": 2410, "Fuel": 600}},
                            {"revenue": 8100, "expenses": {"Feed": 2000, "Fuel": 600}}))

print("\n== 3. Collections ==")
r = coll.risk_score(avg_days_late=12, late_ratio=0.5, invoice_amount=1200, days_outstanding=20)
aid = coll.draft_reminder(conn, {"id": 101, "amount": 1200}, "Smith Co", 10, r)
print("risk", r, "-> queued approval", aid)

print("\n== 4. Ads ==")
camps = {"meta": {"clicks": 1000, "conv": 30, "value": 50}, "google": {"clicks": 800, "conv": 40, "value": 50}}
prop = ads.thompson_allocate(camps, 1000)
print("proposed", prop, "capped", ads.cap_changes({"meta": 500, "google": 500}, prop))
print(ads.ab_test(30, 1000, 52, 1000))

print("\n== 5. Content ==")
print(content.plan_ideas({"peaches": {"on_hand": 300, "weekly_sales": 100}}, ["County fair"], "Rain Saturday"))
print(content.review_reply({"stars": 1, "name": "Ann", "text": "Late"}))

print("\n== 6. Trades ==")
items, rooms = trades.parse_notes("6 outlets, 2 GFCI in kitchen, 40 ft run")
mat, _ = trades.price_materials(items, {"outlet": 4, "gfci": 22, "ft": 0.9})
hrs = trades.labor_hours(items, building_age=60)
print(items, trades.tiers(mat, hrs), trades.code_checklist(rooms), sep="\n")

print("\nPending approvals:", [dict(a)["kind"] for a in approvals.pending(conn)])
