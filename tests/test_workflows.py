from openworks.platform.db import connect
from openworks.platform import approvals, nl
from openworks.farm import engine as farm
from openworks.bookkeeper import engine as books
from openworks.receivables import engine as coll
from openworks.ads import engine as ads
from openworks.content import engine as content
from openworks.trades import engine as trades

def test_farm_load_respects_truck():
    crops = [farm.Crop("t", 3, 1, 1, 3)]
    load = farm.optimize_load(crops, {"t": (40, 50, 60)}, {"t": 500}, truck_lb=30)
    assert load["t"] <= 30

def test_books_rule_and_learning():
    c = books.Categorizer()
    assert c.categorize("x", "Shell")[0] == "Car & Truck"
    c.learn("Joe's Diner", "Meals")
    assert c.categorize("lunch", "Joe's Diner")[0] == "Meals"

def test_books_duplicate():
    t = {"vendor": "A", "amount": -10, "date": "2026-01-01"}
    assert any(k == "duplicate" for k, _ in books.anomalies([t, dict(t)]))

def test_collections_needs_approval():
    conn = connect(":memory:")
    aid = coll.draft_reminder(conn, {"id": 1, "amount": 50}, "X", 5, 0.2)
    assert not approvals.is_approved(conn, aid)

def test_ads_cap():
    assert ads.cap_changes({"a": 100}, {"a": 500})["a"] == 120

def test_ab_no_winner_small_diff():
    assert ads.ab_test(50, 1000, 51, 1000)["winner"] is None

def test_content_caption_limit():
    assert len(content.fit_caption("word " * 100, "x")) <= 280

def test_trades_parse():
    items, rooms = trades.parse_notes("6 outlets, 2 GFCI in kitchen, 40 ft run")
    assert {"item": "gfci", "qty": 2} in items and "kitchen" in rooms

def test_nl_route():
    assert nl.route("Draft a quote for the Smith kitchen") == "trades"

def test_mcp_server_exposes_all_workflows():
    import asyncio, os
    os.environ["OPENWORKS_DB"] = ":memory:"
    from openworks import server
    names = {t.name for t in asyncio.run(server.mcp.list_tools())}
    for prefix in ("farm_", "books_", "collections_", "ads_", "content_", "trades_"):
        assert any(n.startswith(prefix) for n in names), prefix

def test_every_guide_tool_exists_on_server():
    import asyncio, os, sys
    from pathlib import Path
    os.environ["OPENWORKS_DB"] = ":memory:"
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
    from spec import WORKFLOWS
    from spec_hs import HS
    from openworks import server
    names = {t.name for t in asyncio.run(server.mcp.list_tools())}
    assert len(WORKFLOWS) == 16 and len(HS) == 21
    for w in WORKFLOWS + HS:
        for t in w["tools"]:
            assert t in names, (w["slug"], t)


def test_plugin_bundles_valid():
    import sys
    from pathlib import Path
    root = Path(__file__).resolve().parent.parent
    sys.path.insert(0, str(root / "tools"))
    import build
    assert build.validate() == []

def test_demand_calendar_knows_hot_springs():
    from datetime import date
    from openworks.platform.calendar import day_index
    assert "Arkansas Derby" in day_index(date(2027, 4, 10))[1]
    assert day_index(date(2027, 1, 27))[0] < 1 < day_index(date(2027, 7, 3))[0]

def test_connections_example_has_all_three_slots():
    from openworks.platform import connections
    st = connections.status()
    assert {st[s]["provider"] for s in st} == {"quickbooks_online", "square", "shopify", "stripe"}
    assert all(s["write_policy"] in ("draft_only", "approval_required") for s in st.values())

def test_phi_guard():
    from openworks.platform.compliance import phi_guard
    assert not phi_guard("Patient: John Smith, DOB 1/2/1950")["ok"]
    assert phi_guard("Tuesday: 40 slots, 34 booked, 6 no-shows")["ok"]
