"""Connection slots for QuickBooks Online, Square and Shopify (and CSV fallback).

Order of preference for every workflow:
  1. official_connector - the vendor's own ChatGPT plugin / Claude connector (Intuit QuickBooks,
     Square remote MCP at https://mcp.squareup.com/mcp, Shopify). The AI calls those tools directly.
  2. live_api           - this kit's read-only API connectors (openworks/platform/live.py; keys in .env).
  3. csv                - exports dropped in a folder. Always works; used by the demo data.

Copy connections.example.json to $OPENWORKS_DATA/connections.json (outside the repo). Never put secrets in it.
"""
import csv
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SYSTEMS = ("accounting", "pos_payments", "ecommerce", "online_payments")

def data_dir() -> Path:
    return Path(os.environ.get("OPENWORKS_DATA", Path.home() / "openworks-data"))

def load(path: str | Path | None = None) -> dict:
    p = Path(path) if path else data_dir() / "connections.json"
    if not p.exists():
        p = ROOT / "connections.example.json"
    return json.loads(p.read_text(encoding="utf-8"))

def status(cfg: dict | None = None) -> dict:
    """What is configured for each system and which mode will be tried first."""
    cfg = cfg or load()
    out = {}
    for s in SYSTEMS:
        c = cfg.get(s) or {}
        out[s] = {"provider": c.get("provider") or "not set", "try_order": c.get("mode", ["csv"]),
                  "write_policy": c.get("write_policy", "approval_required"),
                  "configured": bool(c.get("provider"))}
    return out

def read_csv(path: str | Path) -> list[dict]:
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

# --- CSV normalizers: turn vendor exports into the shapes the engines use -----------------
def square_payments(rows):
    """Square 'Transactions' export -> {date, location, gross, net, tender}."""
    out = []
    for r in rows:
        out.append({"date": r.get("Date") or r.get("date"), "location": r.get("Location", ""),
                    "gross": float(str(r.get("Gross Sales", r.get("gross", 0))).replace("$", "").replace(",", "") or 0),
                    "net": float(str(r.get("Net Total", r.get("net", 0))).replace("$", "").replace(",", "") or 0),
                    "tender": (r.get("Card Brand") and "card") or r.get("tender", "cash")})
    return out

def shopify_orders(rows):
    """Shopify orders export -> {date, order, sku, qty, price}."""
    return [{"date": (r.get("Created at") or r.get("date", ""))[:10], "order": r.get("Name") or r.get("order"),
             "sku": r.get("Lineitem sku") or r.get("sku"), "qty": float(r.get("Lineitem quantity") or r.get("qty") or 0),
             "price": float(r.get("Lineitem price") or r.get("price") or 0)} for r in rows]

def quickbooks_ar_aging(rows):
    """QuickBooks A/R Aging Detail export -> {customer, invoice, due, amount, days_past_due}."""
    return [{"customer": r.get("Customer") or r.get("customer"), "invoice": r.get("Num") or r.get("invoice"),
             "due": r.get("Due Date") or r.get("due"),
             "amount": float(str(r.get("Open Balance") or r.get("amount") or 0).replace(",", "")),
             "days_past_due": int(r.get("Past Due") or r.get("days_past_due") or 0)} for r in rows]

ADAPTERS = {
    "stripe": {"official": "Stripe connector/plugin if available in your ChatGPT/Claude workspace",
               "self_hosted": "live_api with a RESTRICTED read-only key (rk_live_...)",
               "csv": ["Payouts", "Invoices", "Balance transactions"],
               "scopes": ["Read: Payouts, Invoices, Balance transactions, Customers"]},
    "quickbooks_online": {"official": "Intuit QuickBooks plugin (ChatGPT) / QuickBooks connector (Claude)",
                          "self_hosted": "github.com/intuit/quickbooks-online-mcp-server (your own Intuit app + OAuth)",
                          "csv": ["P&L", "A/R Aging Detail", "Transaction Detail by Account"],
                          "read_only_note": "Intuit's accounting scope is read+write; this kit enforces draft-only writes."},
    "square": {"official": "Square remote MCP https://mcp.squareup.com/mcp (OAuth)",
               "self_hosted": "npx square-mcp-server start (ACCESS_TOKEN env var; beta)",
               "csv": ["Transactions", "Item Sales", "Payouts"],
               "scopes": ["MERCHANT_PROFILE_READ", "PAYMENTS_READ", "ORDERS_READ", "ITEMS_READ", "INVENTORY_READ",
                          "PAYOUTS_READ", "TIMECARDS_READ", "CUSTOMERS_READ"]},
    "shopify": {"official": "Shopify plugin (ChatGPT) / Shopify connector (Claude); approve access in Shopify admin",
                "self_hosted": "GraphQL Admin API app (Shopify advises against hand-made tokens for AI tools)",
                "csv": ["Orders", "Products", "Inventory"],
                "scopes": ["read_orders", "read_products", "read_inventory", "read_customers", "read_reports"]},
}
