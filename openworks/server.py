"""OpenWorks MCP server: exposes all six workflows as tools to Claude and ChatGPT.

Claude Desktop (local):   python -m openworks.server
ChatGPT (remote, HTTPS):  python -m openworks.server --http --port 8000
                          then expose it with a tunnel (e.g. ngrok/cloudflared)
                          and add  https://<tunnel>/mcp  as an app in ChatGPT.
"""
import argparse
import os

from mcp.server.mcpserver import MCPServer

from .platform import envfile as _envfile
_envfile.load()   # private .env (API keys, login settings) before anything reads the environment
from mcp.types import ToolAnnotations

from .platform.db import connect
from .platform import approvals, nl
from .platform import auth as ow_auth
from .farm import engine as farm
from .bookkeeper import engine as books
from .receivables import engine as coll
from .ads import engine as ads
from .content import engine as content
from .trades import engine as trades
from .matching import engine as matching
from .freight import engine as freight
from .vendors import engine as vendors
from .inventory import engine as inventory
from .cashrec import engine as cashrec
from .pricing import engine as pricing
from .prospecting import engine as prospecting
from .leads import engine as leads
from .knowledge import engine as knowledge
from .scheduling import engine as scheduling

DB_PATH = os.environ.get("OPENWORKS_DB", "openworks.db")
conn = connect(DB_PATH)
_categorizer = books.Categorizer()

READ = ToolAnnotations(readOnlyHint=True, destructiveHint=False, openWorldHint=False)
WRITE = ToolAnnotations(readOnlyHint=False, destructiveHint=False, openWorldHint=False)

_verifier, _auth = ow_auth.server_auth()

mcp = MCPServer(
    name="openworks",
    token_verifier=_verifier,
    auth=_auth,
    instructions=(
        "OpenWorks: 37 small-business workflows (16 general + 21 for Hot Springs, AR business types) (farm, books, collections, ads, content, trades, PO matching, freight audit, "
        "vendor prices, inventory, cash reconciliation, competitor pricing, B2B outreach, lead response, knowledge base, scheduling). "
        "Tools that would message customers, publish posts or change budgets only QUEUE an approval; "
        "nothing is sent until the owner approves it with decide_approval."
    ),
)

# ---------------- 1. Farm ----------------
@mcp.tool(annotations=READ)
def farm_forecast(history: list[float], weather_factor: float = 1.0, event_factor: float = 1.0,
                  season_factor: float = 1.0) -> dict:
    """Forecast next market's sales for one crop as a low/likely/high range from past weekly sales."""
    lo, mid, hi = farm.forecast(history, weather_factor, event_factor, season_factor)
    return {"low": lo, "likely": mid, "high": hi}

@mcp.tool(annotations=READ)
def farm_sunday_plan(crops: list[dict], sales_history: dict[str, list[float]],
                     on_hand: dict[str, float], truck_capacity_lb: float) -> dict:
    """Weekly market plan: pick list, truck load, low/likely/high forecast and price card.
    crops: [{name, price, cost, weight, shelf_days}]."""
    return farm.sunday_plan([farm.Crop(**c) for c in crops], sales_history, on_hand, truck_capacity_lb)

@mcp.tool(annotations=READ)
def farm_planting_plan(season: dict[str, dict]) -> dict:
    """Recommend plant more/keep/less per crop. season: {crop: {profit_per_bed, sell_through}}."""
    return farm.planting_plan(season)

# ---------------- 2. Bookkeeper ----------------
@mcp.tool(annotations=READ)
def books_categorize(description: str, vendor: str = "") -> dict:
    """Categorize a bank transaction; low-confidence results are marked for review."""
    cat, conf, src = _categorizer.categorize(description, vendor)
    return {"category": cat, "confidence": conf, "source": src, "needs_review": _categorizer.needs_review(conf)}

@mcp.tool(annotations=READ)
def books_anomalies(transactions: list[dict]) -> list[dict]:
    """Flag duplicates, new subscriptions, price increases and unusually large bills.
    transactions: [{vendor, amount, date}]."""
    return [{"flag": f, "transaction": t} for f, t in books.anomalies(transactions)]

@mcp.tool(annotations=READ)
def books_cash_forecast(start_cash: float, weekly_in: list[float], weekly_out: list[float]) -> list[dict]:
    """Project weekly cash balances (e.g. 13 weeks) and flag shortfalls."""
    return books.cash_forecast(start_cash, weekly_in, weekly_out)

@mcp.tool(annotations=READ)
def books_monthly_summary(this_month: dict, last_month: dict) -> str:
    """Plain-English profit summary. Each month: {revenue, expenses: {category: amount}}."""
    return books.monthly_summary(this_month, last_month)

@mcp.tool(annotations=READ)
def books_cpa_worksheet(net_profit_ytd: float, quarters_elapsed: int) -> dict:
    """Planning estimate of the quarterly tax payment, labeled for the owner's CPA (not tax advice)."""
    return books.cpa_worksheet(net_profit_ytd, quarters_elapsed)

@mcp.tool(annotations=READ)
def books_close_packet(month: str, reconciliations: list[dict], transactions: list[dict],
                       review_queue: list[dict], summary: str) -> dict:
    """Assemble the month-end close packet for the accountant.
    reconciliations: [{account, book_balance, bank_balance}]."""
    recs = [dict(books.reconcile(r["book_balance"], r["bank_balance"], []), account=r["account"])
            for r in reconciliations]
    return books.close_packet(month, recs, books.anomalies(transactions), review_queue, summary)

# ---------------- 3. Collections ----------------
@mcp.tool(annotations=READ)
def collections_risk(avg_days_late: float, late_ratio: float, invoice_amount: float,
                     days_outstanding: int) -> float:
    """Probability (0-1) that this invoice will be paid late."""
    return coll.risk_score(avg_days_late, late_ratio, invoice_amount, days_outstanding)

@mcp.tool(annotations=WRITE)
def collections_queue_reminder(invoice_id: int, amount: float, customer: str,
                               days_past_due: int, risk: float, sms_consent: bool = False) -> dict:
    """Draft the next reminder in the escalation sequence and QUEUE it for owner approval (not sent).
    Texts are only drafted for customers with recorded SMS consent."""
    aid = coll.draft_reminder(conn, {"id": invoice_id, "amount": amount}, customer, days_past_due, risk, sms_consent)
    return {"approval_id": aid, "status": "pending" if aid else "no reminder due yet"}

@mcp.tool(annotations=READ)
def collections_dso(invoices: list[dict]) -> dict:
    """Days sales outstanding per customer. invoices: [{customer, issued, paid_on, due}]."""
    return coll.dso(invoices)

# ---------------- 4. Ads ----------------
@mcp.tool(annotations=READ)
def ads_allocate_budget(campaigns: dict[str, dict], weekly_budget: float,
                        current_spend: dict[str, float] | None = None) -> dict:
    """Bayesian bandit budget split, capped at +/-20% change per week.
    campaigns: {name: {clicks, conv, value}}."""
    proposed = ads.thompson_allocate(campaigns, weekly_budget)
    return {"proposed": proposed,
            "capped": ads.cap_changes(current_spend, proposed) if current_spend else proposed}

@mcp.tool(annotations=READ)
def ads_weekly_review(campaigns: dict[str, dict], current_spend: dict[str, float], weekly_budget: float) -> dict:
    """Monday ad brief: honest 'not enough data' check, capped budget proposals for owner approval.
    campaigns: {name: {clicks, conv, value}}."""
    return ads.weekly_review(campaigns, current_spend, weekly_budget)

@mcp.tool(annotations=READ)
def ads_ab_test(conv_a: int, n_a: int, conv_b: int, n_b: int) -> dict:
    """Two-proportion z-test; declares a winner only when significant at 5%."""
    return ads.ab_test(conv_a, n_a, conv_b, n_b)

@mcp.tool(annotations=READ)
def ads_sample_size(baseline_rate: float, lift: float) -> int:
    """Visitors needed per variant to detect a relative lift (80% power, 5% significance)."""
    return ads.sample_size(baseline_rate, lift)

# ---------------- 5. Content ----------------
@mcp.tool(annotations=READ)
def content_voice_profile(past_posts: list[str]) -> dict:
    """Learn the owner's tone (length, emoji, exclamations, favorite words) from past posts."""
    return content.voice_profile(past_posts)

@mcp.tool(annotations=READ)
def content_ideas(inventory: dict[str, dict], events: list[str], weather: str) -> list[str]:
    """Post ideas from overstock, local events and weather. inventory: {item: {on_hand, weekly_sales}}."""
    return content.plan_ideas(inventory, events, weather)

@mcp.tool(annotations=WRITE)
def content_queue_post(platform: str, caption: str, when: str) -> dict:
    """Fit a caption to the platform and QUEUE it for owner approval (not published)."""
    return {"approval_id": content.queue_post(conn, platform, caption, when), "status": "pending"}

@mcp.tool(annotations=WRITE)
def content_gbp_post(offer: str, when: str, cta: str = "Call now", url: str = "") -> dict:
    """Draft a Google Business Profile post and QUEUE it for approval."""
    post = content.gbp_post(offer, cta, url)
    return {"post": post, "approval_id": approvals.submit(conn, "content", "publish_post", dict(post, when=when))}

@mcp.tool(annotations=READ)
def content_review_reply(stars: int, name: str, text: str) -> dict:
    """Draft a reply to a review; 1-2 star reviews are escalated to the owner."""
    draft, esc = content.review_reply({"stars": stars, "name": name, "text": text})
    return {"draft": draft, "escalate_to_owner": esc}

# ---------------- 6. Trades ----------------
@mcp.tool(annotations=READ)
def trades_estimate(site_notes: str, price_list: dict[str, float], building_age: int = 0,
                    labor_rate: float = 85, history_ratio: float = 1.0) -> dict:
    """Turn site notes ('6 outlets, 2 GFCI in kitchen, 40 ft run') into line items,
    good/better/best prices and a code checklist."""
    items, rooms = trades.parse_notes(site_notes)
    mats, _ = trades.price_materials(items, price_list)
    hrs = trades.labor_hours(items, history_ratio, building_age)
    return {"line_items": items, "materials": mats, "labor_hours": hrs,
            "tiers": trades.tiers(mats, hrs, labor_rate), "code_checklist": trades.code_checklist(rooms),
            "code_note": trades.CODE_DISCLAIMER}

@mcp.tool(annotations=READ)
def trades_extract_quote(quote_text: str) -> dict:
    """Turn supplier quote text (from a PDF/photo) into line items; unclear lines are flagged for review."""
    return trades.extract_quote_lines(quote_text)

@mcp.tool(annotations=READ)
def trades_route_invoice(invoice_text: str, jobs: list[dict]) -> dict:
    """Match a subcontractor/vendor invoice to a job and flag over-budget amounts.
    jobs: [{job_no, address, customer, budget_remaining}]."""
    return trades.route_invoice(invoice_text, jobs)

@mcp.tool(annotations=READ)
def trades_win_rate(bids: list[dict]) -> dict:
    """Win rate by job type. bids: [{job_type, won (0/1)}]."""
    return trades.win_rate(bids)


# ---------------- 7. PO / shipment / invoice match ----------------
@mcp.tool(annotations=READ)
def match_three_way(pos: list[dict], shipments: list[dict], invoices: list[dict]) -> list[dict]:
    """Compare invoices to purchase orders and receipts; return mismatches with $ impact.
    Rows: pos {po, sku, qty, price}, shipments {po, sku, qty}, invoices {invoice, po, sku, qty, price}."""
    return matching.three_way_match(pos, shipments, invoices)

@mcp.tool(annotations=WRITE)
def match_dispute_letter(vendor: str, issues: list[dict]) -> dict:
    """Draft a dispute letter for a vendor and QUEUE it for owner approval."""
    letter = matching.dispute_letter(vendor, issues)
    return {"letter": letter, "approval_id": approvals.submit(conn, "po-match", "send_message",
                                                              {"to": vendor, "text": letter})}

# ---------------- 8. Freight audit ----------------
@mcp.tool(annotations=READ)
def freight_audit(shipments: list[dict], rate_card: dict, residential_fee: float = 0.0) -> dict:
    """Find carrier overcharges and duplicate tracking numbers.
    rate_card: {service: {zone: [[max_lb, price], ...]}}."""
    rc = {s: {str(z): [tuple(t) for t in tiers] for z, tiers in zones.items()} for s, zones in rate_card.items()}
    over = freight.audit(shipments, rc, residential_fee)
    return {"overcharges": over, "duplicates": freight.duplicate_tracking(shipments), **freight.claim_summary(over)}

# ---------------- 9. Vendor prices ----------------
def _prices(rows):
    return {(r[0], r[1]): float(r[2]) for r in rows}

@mcp.tool(annotations=READ)
def vendors_price_changes(previous: list[list], current: list[list], threshold: float = 0.03) -> list[dict]:
    """Price changes above threshold. Rows: [vendor, sku, price]."""
    return vendors.price_changes(_prices(previous), _prices(current), threshold)

@mcp.tool(annotations=READ)
def vendors_best_vendor(current: list[list], current_vendor: dict[str, str] | None = None,
                        monthly_qty: dict[str, float] | None = None) -> dict:
    """Cheapest vendor per SKU and monthly savings from switching. Rows: [vendor, sku, price]."""
    cur = _prices(current)
    out = {"best": vendors.best_vendor(cur)}
    if current_vendor and monthly_qty:
        out["monthly_savings"] = vendors.savings(current_vendor, cur, monthly_qty)
    return out

# ---------------- 10. Inventory ----------------
@mcp.tool(annotations=READ)
def inventory_reorder_list(items: list[dict]) -> dict:
    """Reorder list (most urgent first) and dead stock.
    items: [{sku, name, on_hand, daily_sales:[...], lead_days, case_qty, days_since_last_sale}]."""
    return {"reorder": inventory.reorder_list(items), "dead_stock": inventory.dead_stock(items)}

# ---------------- 11. Cash reconciliation ----------------
@mcp.tool(annotations=READ)
def cashrec_reconcile(pos_days: list[dict], deposits: list[dict], tolerance: float = 5.0, lag_days: int = 3) -> dict:
    """Match POS cash/card totals to bank deposits per location; flag variances and missing deposits."""
    rows, unmatched = cashrec.reconcile(pos_days, deposits, tolerance, lag_days)
    return {"issues": [r for r in rows if r["status"] != "ok"], "by_location": cashrec.summary(rows),
            "unmatched_deposits": unmatched}

# ---------------- 12. Competitor pricing ----------------
@mcp.tool(annotations=READ)
def pricing_grid(mine: dict[str, float], competitors: dict[str, dict[str, float]]) -> list[dict]:
    """Your price vs. competitors' low/median/high per item."""
    return pricing.price_grid(mine, competitors)

@mcp.tool(annotations=READ)
def pricing_suggestions(mine: dict[str, float], competitors: dict[str, dict[str, float]],
                        unit_cost: dict[str, float], target_margin: float = 0.65) -> list[dict]:
    """Price moves toward market, capped at 10% and never below the margin floor. Owner decides."""
    return pricing.suggestions(pricing.price_grid(mine, competitors), unit_cost, target_margin)

# ---------------- 13. B2B outreach ----------------
@mcp.tool(annotations=READ)
def prospect_shortlist(prospects: list[dict], ideal: dict, n: int = 10) -> list[dict]:
    """Rank prospects by fit to the ideal customer. ideal: {types, max_miles, keywords}."""
    return prospecting.shortlist(prospects, ideal, n)

@mcp.tool(annotations=READ)
def prospect_outreach_brief(prospect: dict, owner_voice: dict, offer: str) -> dict:
    """Brief for drafting a <=120-word email in the owner's voice. Drafts must be approved before sending."""
    return prospecting.outreach_brief(prospect, owner_voice, offer)

# ---------------- 14. Lead response ----------------
@mcp.tool(annotations=READ)
def leads_classify_and_draft(message: str, name: str, templates: dict, open_slots: list[str]) -> dict:
    """Classify an inquiry and draft a reply from owner-approved templates.
    mode: auto_send_ok | needs_approval | escalate (complaints are never auto-answered)."""
    intent = leads.classify(message)
    text, mode = leads.draft_reply(intent, name, templates, open_slots)
    return {"intent": intent, "draft": text, "mode": mode}

# ---------------- 15. Ask the binder ----------------
@mcp.tool(annotations=READ)
def binder_search(question: str, documents: dict[str, str], k: int = 3) -> dict:
    """Search company documents and return cited passages. Safety-critical questions are flagged for a human."""
    return {"results": knowledge.Binder(documents).search(question, k), "needs_human": knowledge.needs_human(question)}

# ---------------- 16. Labor scheduling ----------------
@mcp.tool(annotations=READ)
def labor_recommend(forecast_sales_by_hour: dict[str, float], scheduled: dict[str, int],
                    sales_per_labor_hour: float = 75.0, minimum: int = 2, wage: float = 15.0) -> dict:
    """Recommended staff per hour vs. current schedule, labor % and hours that could be saved."""
    f = {int(h): v for h, v in forecast_sales_by_hour.items()}
    sch = {int(h): v for h, v in scheduled.items()}
    need = scheduling.staff_needed(f, sales_per_labor_hour, minimum)
    return {"recommended": need, "changes": scheduling.compare(sch, need),
            "hours_saved": scheduling.hours_saved(sch, need),
            "labor_pct_now": scheduling.labor_pct(sum(sch.values()), wage, sum(f.values())),
            "labor_pct_recommended": scheduling.labor_pct(sum(need.values()), wage, sum(f.values()))}

# ---------------- Shared platform ----------------
@mcp.tool(annotations=READ)
def list_pending_approvals() -> list[dict]:
    """Everything waiting for the owner's approval."""
    return [dict(r) for r in approvals.pending(conn)]

@mcp.tool(annotations=WRITE)
def decide_approval(approval_id: int, approve: bool, reason: str = "") -> dict:
    """Approve or reject a queued item. Only call this when the owner has explicitly said so.
    Over the remote server this needs the openworks:approve scope (give it only to the owner)."""
    if not ow_auth.has_scope(ow_auth.APPROVE_SCOPE):
        return {"approval_id": approval_id, "error": "Your login doesn't have permission to approve (openworks:approve)."}
    approvals.decide(conn, approval_id, approve, reason)
    return {"approval_id": approval_id, "approved": approve}

@mcp.tool(annotations=READ)
def route_question(question: str) -> str:
    """Which workflow a plain-English question belongs to."""
    return nl.route(question)


from . import hs_tools  # noqa: E402
hs_tools.register(mcp, approvals, conn)


def main():
    p = argparse.ArgumentParser(description="OpenWorks MCP server")
    p.add_argument("--http", action="store_true", help="serve over HTTP for ChatGPT (default: stdio for Claude)")
    p.add_argument("--host", default="127.0.0.1")
    p.add_argument("--port", type=int, default=8000)
    a = p.parse_args()
    if a.http:
        mode = os.environ.get("OPENWORKS_AUTH_MODE", "none").lower()
        if not ow_auth.safe_to_bind(a.host, mode):
            raise SystemExit("Refusing to listen on a public address without login. Set OPENWORKS_AUTH_MODE=oauth "
                             "(see docs/REMOTE_SERVER_AND_LOGIN.md) or use --host 127.0.0.1.")
        if mode == "none":
            print("OpenWorks: no login (local only). Do not point a public tunnel at this without OPENWORKS_AUTH_MODE.")
        mcp.run("streamable-http", host=a.host, port=a.port)
    else:
        mcp.run("stdio")


if __name__ == "__main__":
    main()
