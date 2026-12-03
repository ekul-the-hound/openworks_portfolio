"""Live, read-only connectors: QuickBooks Online, Square, Shopify, Stripe.

These replace CSV exports when the official ChatGPT/Claude connector isn't available (or when a
scheduled run needs data with no chat open). Rules:
  * READ ONLY. Only GET requests, Square's *search* endpoints and Shopify GraphQL *queries*.
    Anything that would change data raises ReadOnlyViolation.
  * Secrets come from environment variables only - never from connections.json, never logged,
    never returned to the AI. QuickBooks' rotating refresh token is stored in $OPENWORKS_DATA/secrets/.
  * Output is normalized to the same shapes the workflow engines use for CSV exports.

Environment variables (put them in a .env file outside the repo, or in your host's secret store):
  QuickBooks: QBO_CLIENT_ID, QBO_CLIENT_SECRET, QBO_REFRESH_TOKEN, QBO_REALM_ID, QBO_ENV=production|sandbox
  Square:     SQUARE_ACCESS_TOKEN, SQUARE_ENV=production|sandbox, SQUARE_VERSION (API version date, optional)
  Shopify:    SHOPIFY_SHOP=your-store.myshopify.com, SHOPIFY_ACCESS_TOKEN, SHOPIFY_API_VERSION (optional)
  Stripe:     STRIPE_API_KEY  (use a *restricted* read-only key, rk_live_...)
"""
import base64
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict
from pathlib import Path

DEFAULT_SQUARE_VERSION = "2025-10-16"       # override with SQUARE_VERSION
DEFAULT_SHOPIFY_VERSION = "2026-10"         # override with SHOPIFY_API_VERSION
MINOR_VERSION = "75"                        # QuickBooks minorversion


class ReadOnlyViolation(Exception):
    pass


class NotConfigured(Exception):
    pass


def http(method, url, headers=None, body=None, retries=3):
    """Default transport (stdlib). Returns (status, headers, parsed_json). Retries 429/5xx with backoff."""
    data = None if body is None else (body if isinstance(body, bytes) else json.dumps(body).encode())
    for attempt in range(retries + 1):
        req = urllib.request.Request(url, data=data, method=method, headers=headers or {})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                raw = r.read()
                return r.status, dict(r.headers), (json.loads(raw) if raw else {})
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and attempt < retries:
                time.sleep(float(e.headers.get("Retry-After", 2 ** attempt)))
                continue
            raw = e.read()
            try:
                detail = json.loads(raw)
            except Exception:
                detail = raw.decode(errors="replace")[:300]
            raise RuntimeError(f"{method} {url.split('?')[0]} -> HTTP {e.code}: {detail}") from None


def _need(*names):
    missing = [n for n in names if not os.environ.get(n)]
    if missing:
        raise NotConfigured("Missing environment variables: " + ", ".join(missing))
    return [os.environ[n] for n in names]


def _secrets_dir() -> Path:
    d = Path(os.environ.get("OPENWORKS_DATA", Path.home() / "openworks-data")) / "secrets"
    d.mkdir(parents=True, exist_ok=True)
    return d


# =====================================================================================  QuickBooks
class QuickBooks:
    TOKEN_URL = "https://oauth.platform.intuit.com/oauth2/v1/tokens/bearer"

    def __init__(self, transport=http):
        self.client_id, self.client_secret, self.realm = _need("QBO_CLIENT_ID", "QBO_CLIENT_SECRET", "QBO_REALM_ID")
        self.env = os.environ.get("QBO_ENV", "production")
        self.base = ("https://sandbox-quickbooks.api.intuit.com" if self.env == "sandbox"
                     else "https://quickbooks.api.intuit.com") + f"/v3/company/{self.realm}"
        self.t = transport
        self._access, self._exp = None, 0

    def _refresh_token(self):
        f = _secrets_dir() / "qbo_refresh_token"
        if f.exists():
            return f.read_text().strip()
        return _need("QBO_REFRESH_TOKEN")[0]

    def _token(self):
        if self._access and time.time() < self._exp - 60:
            return self._access
        basic = base64.b64encode(f"{self.client_id}:{self.client_secret}".encode()).decode()
        body = urllib.parse.urlencode({"grant_type": "refresh_token", "refresh_token": self._refresh_token()}).encode()
        _, _, j = self.t("POST", self.TOKEN_URL, {"Authorization": f"Basic {basic}", "Accept": "application/json",
                                                  "Content-Type": "application/x-www-form-urlencoded"}, body)
        self._access, self._exp = j["access_token"], time.time() + int(j.get("expires_in", 3600))
        if j.get("refresh_token"):                       # Intuit rotates refresh tokens - keep the newest
            p = _secrets_dir() / "qbo_refresh_token"
            p.write_text(j["refresh_token"])
            try:
                os.chmod(p, 0o600)
            except OSError:
                pass
        return self._access

    def _get(self, path, params=None):
        q = urllib.parse.urlencode({**(params or {}), "minorversion": MINOR_VERSION})
        _, _, j = self.t("GET", f"{self.base}/{path}?{q}", {"Authorization": f"Bearer {self._token()}",
                                                            "Accept": "application/json"})
        return j

    def query(self, sql, page=500):
        if not re.match(r"^\s*select\b", sql, re.I):
            raise ReadOnlyViolation("QuickBooks: only SELECT queries are allowed")
        out, start = [], 1
        while True:
            j = self._get("query", {"query": f"{sql} STARTPOSITION {start} MAXRESULTS {page}"})
            qr = j.get("QueryResponse") or {}
            rows = next((v for v in qr.values() if isinstance(v, list)), [])
            out += rows
            if len(rows) < page:
                return out
            start += page

    def report(self, name, **params):
        return self._get(f"reports/{name}", params)

    # --- normalized datasets
    def open_invoices(self):
        rows = self.query("SELECT * FROM Invoice WHERE Balance > '0'")
        return [{"id": r.get("DocNumber") or r.get("Id"), "customer": (r.get("CustomerRef") or {}).get("name"),
                 "issued": r.get("TxnDate"), "due": r.get("DueDate"), "amount": float(r.get("Balance", 0)),
                 "total": float(r.get("TotalAmt", 0))} for r in rows]

    def bills(self, start, end):
        rows = self.query(f"SELECT * FROM Bill WHERE TxnDate >= '{start}' AND TxnDate <= '{end}'")
        return [{"date": r.get("TxnDate"), "vendor": (r.get("VendorRef") or {}).get("name"),
                 "amount": float(r.get("TotalAmt", 0)), "invoice": r.get("DocNumber")} for r in rows]

    def deposits(self, start, end):
        rows = self.query(f"SELECT * FROM Deposit WHERE TxnDate >= '{start}' AND TxnDate <= '{end}'")
        return [{"date": r.get("TxnDate"), "amount": float(r.get("TotalAmt", 0)),
                 "account": (r.get("DepositToAccountRef") or {}).get("name")} for r in rows]

    def purchases(self, start, end):
        rows = self.query(f"SELECT * FROM Purchase WHERE TxnDate >= '{start}' AND TxnDate <= '{end}'")
        return [{"date": r.get("TxnDate"), "vendor": (r.get("EntityRef") or {}).get("name", ""),
                 "description": (r.get("PrivateNote") or ""), "amount": -float(r.get("TotalAmt", 0))} for r in rows]

    def profit_and_loss(self, start, end):
        return self.report("ProfitAndLoss", start_date=start, end_date=end)


# =====================================================================================  Square
class Square:
    def __init__(self, transport=http):
        (self.token,) = _need("SQUARE_ACCESS_TOKEN")
        sandbox = os.environ.get("SQUARE_ENV", "production") == "sandbox"
        self.base = "https://connect.squareupsandbox.com/v2" if sandbox else "https://connect.squareup.com/v2"
        self.version = os.environ.get("SQUARE_VERSION", DEFAULT_SQUARE_VERSION)
        self.t = transport

    def _h(self):
        return {"Authorization": f"Bearer {self.token}", "Square-Version": self.version, "Content-Type": "application/json"}

    def _get_all(self, path, key, params=None):
        out, cursor = [], None
        while True:
            q = dict(params or {})
            if cursor:
                q["cursor"] = cursor
            _, _, j = self.t("GET", f"{self.base}/{path}?{urllib.parse.urlencode(q)}", self._h())
            out += j.get(key, [])
            cursor = j.get("cursor")
            if not cursor:
                return out

    def _search(self, path, body, key):
        if not path.endswith("/search") and not path.endswith("/batch-retrieve"):
            raise ReadOnlyViolation("Square: only search/batch-retrieve POSTs are allowed")
        out, cursor = [], None
        while True:
            b = dict(body, **({"cursor": cursor} if cursor else {}))
            _, _, j = self.t("POST", f"{self.base}/{path}", self._h(), b)
            out += j.get(key, [])
            cursor = j.get("cursor")
            if not cursor:
                return out

    def locations(self):
        _, _, j = self.t("GET", f"{self.base}/locations", self._h())
        return [{"id": l["id"], "name": l.get("name")} for l in j.get("locations", [])]

    def payments(self, start, end, location_id=None):
        p = {"begin_time": f"{start}T00:00:00Z", "end_time": f"{end}T23:59:59Z"}
        if location_id:
            p["location_id"] = location_id
        return self._get_all("payments", "payments", p)

    def daily_sales(self, start, end, location_id=None):
        """-> [{location, date, cash, card}] for cash reconciliation."""
        agg = defaultdict(lambda: {"cash": 0.0, "card": 0.0})
        for p in self.payments(start, end, location_id):
            if p.get("status") != "COMPLETED":
                continue
            amt = p.get("amount_money", {}).get("amount", 0) / 100
            kind = "cash" if p.get("source_type") == "CASH" else "card"
            agg[(p.get("location_id"), p.get("created_at", "")[:10])][kind] += amt
        return [{"location": l, "date": d, "cash": round(v["cash"], 2), "card": round(v["card"], 2)}
                for (l, d), v in sorted(agg.items())]

    def payouts(self, start, end, location_id=None):
        p = {"begin_time": f"{start}T00:00:00Z", "end_time": f"{end}T23:59:59Z"}
        if location_id:
            p["location_id"] = location_id
        rows = self._get_all("payouts", "payouts", p)
        return [{"location": r.get("location_id"), "date": (r.get("arrival_date") or r.get("created_at", ""))[:10],
                 "amount": r.get("amount_money", {}).get("amount", 0) / 100, "type": "card", "status": r.get("status")}
                for r in rows]

    def item_sales(self, start, end, location_ids):
        body = {"location_ids": location_ids, "query": {"filter": {
            "date_time_filter": {"closed_at": {"start_at": f"{start}T00:00:00Z", "end_at": f"{end}T23:59:59Z"}},
            "state_filter": {"states": ["COMPLETED"]}}, "sort": {"sort_field": "CLOSED_AT"}}}
        out = defaultdict(lambda: {"qty": 0.0, "sales": 0.0})
        daily = defaultdict(lambda: defaultdict(float))
        for o in self._search("orders/search", body, "orders"):
            day = o.get("closed_at", "")[:10]
            for li in o.get("line_items", []):
                k = li.get("catalog_object_id") or li.get("name")
                q = float(li.get("quantity", 0))
                out[k]["qty"] += q
                out[k]["name"] = li.get("name")
                out[k]["sales"] += li.get("gross_sales_money", {}).get("amount", 0) / 100
                daily[k][day] += q
        return [{"sku": k, "name": v.get("name"), "qty": v["qty"], "sales": round(v["sales"], 2),
                 "daily": dict(daily[k])} for k, v in out.items()]

    def inventory(self, catalog_object_ids):
        rows = self._search("inventory/counts/batch-retrieve", {"catalog_object_ids": catalog_object_ids}, "counts")
        return {r["catalog_object_id"]: float(r.get("quantity", 0)) for r in rows if r.get("state") == "IN_STOCK"}


# =====================================================================================  Shopify
class Shopify:
    def __init__(self, transport=http):
        self.shop, self.token = _need("SHOPIFY_SHOP", "SHOPIFY_ACCESS_TOKEN")
        self.version = os.environ.get("SHOPIFY_API_VERSION", DEFAULT_SHOPIFY_VERSION)
        self.url = f"https://{self.shop}/admin/api/{self.version}/graphql.json"
        self.t = transport

    def gql(self, query, variables=None):
        if re.search(r"\bmutation\b", query, re.I):
            raise ReadOnlyViolation("Shopify: mutations are not allowed")
        _, _, j = self.t("POST", self.url, {"X-Shopify-Access-Token": self.token, "Content-Type": "application/json"},
                         {"query": query, "variables": variables or {}})
        if j.get("errors"):
            raise RuntimeError(f"Shopify GraphQL error: {j['errors']}")
        return j["data"]

    def _paged(self, query, root, variables):
        out, after = [], None
        while True:
            d = self.gql(query, dict(variables, after=after))[root]
            out += [e["node"] for e in d["edges"]]
            if not d["pageInfo"]["hasNextPage"]:
                return out
            after = d["pageInfo"]["endCursor"]

    ORDERS = """query($q: String!, $after: String) { orders(first: 100, after: $after, query: $q) {
      pageInfo { hasNextPage endCursor }
      edges { node { name createdAt
        lineItems(first: 100) { edges { node { sku quantity originalUnitPriceSet { shopMoney { amount } } } } } } } } }"""

    PRODUCTS = """query($after: String) { productVariants(first: 100, after: $after) {
      pageInfo { hasNextPage endCursor }
      edges { node { sku displayName inventoryQuantity price } } } }"""

    def order_lines(self, start, end):
        rows = self._paged(self.ORDERS, "orders", {"q": f"created_at:>={start} created_at:<={end}"})
        return [{"date": o["createdAt"][:10], "order": o["name"], "sku": li["node"]["sku"], "qty": li["node"]["quantity"],
                 "price": float(li["node"]["originalUnitPriceSet"]["shopMoney"]["amount"])}
                for o in rows for li in o["lineItems"]["edges"]]

    def inventory(self):
        return [{"sku": v["sku"], "name": v["displayName"], "on_hand": v["inventoryQuantity"], "price": float(v["price"])}
                for v in self._paged(self.PRODUCTS, "productVariants", {})]


# =====================================================================================  Stripe
class Stripe:
    BASE = "https://api.stripe.com/v1"

    def __init__(self, transport=http):
        (self.key,) = _need("STRIPE_API_KEY")
        if self.key.startswith("sk_live_"):
            print("OpenWorks: STRIPE_API_KEY is a full secret key. Use a restricted read-only key (rk_live_...).")
        self.t = transport

    def _list(self, path, params):
        out, after = [], None
        while True:
            q = dict(params, limit=100, **({"starting_after": after} if after else {}))
            auth = base64.b64encode(f"{self.key}:".encode()).decode()
            _, _, j = self.t("GET", f"{self.BASE}/{path}?{urllib.parse.urlencode(q)}", {"Authorization": f"Basic {auth}"})
            out += j.get("data", [])
            if not j.get("has_more"):
                return out
            after = out[-1]["id"]

    @staticmethod
    def _ts(d, end=False):
        import datetime as dt
        x = dt.datetime.fromisoformat(d).replace(tzinfo=dt.timezone.utc)
        return int(x.timestamp()) + (86399 if end else 0)

    def payouts(self, start, end):
        rows = self._list("payouts", {"created[gte]": self._ts(start), "created[lte]": self._ts(end, True)})
        import datetime as dt
        return [{"date": dt.datetime.fromtimestamp(r["arrival_date"], dt.timezone.utc).date().isoformat(),
                 "amount": r["amount"] / 100, "type": "card", "status": r["status"]} for r in rows]

    def open_invoices(self):
        import datetime as dt
        rows = self._list("invoices", {"status": "open"})
        day = lambda t: dt.datetime.fromtimestamp(t, dt.timezone.utc).date().isoformat() if t else None
        return [{"id": r.get("number") or r["id"], "customer": r.get("customer_name") or r.get("customer"),
                 "issued": day(r.get("created")), "due": day(r.get("due_date")), "amount": r["amount_remaining"] / 100,
                 "pay_link": r.get("hosted_invoice_url")} for r in rows]

    def fees(self, start, end):
        rows = self._list("balance_transactions", {"created[gte]": self._ts(start), "created[lte]": self._ts(end, True)})
        return {"gross": round(sum(r["amount"] for r in rows) / 100, 2), "fees": round(sum(r["fee"] for r in rows) / 100, 2)}


SYSTEMS = {"quickbooks": (QuickBooks, ["QBO_CLIENT_ID", "QBO_CLIENT_SECRET", "QBO_REALM_ID", "QBO_REFRESH_TOKEN"]),
           "square": (Square, ["SQUARE_ACCESS_TOKEN"]),
           "shopify": (Shopify, ["SHOPIFY_SHOP", "SHOPIFY_ACCESS_TOKEN"]),
           "stripe": (Stripe, ["STRIPE_API_KEY"])}

DATASETS = {
    "quickbooks": {"open_invoices": lambda c, s, e, o: c.open_invoices(), "bills": lambda c, s, e, o: c.bills(s, e),
                   "deposits": lambda c, s, e, o: c.deposits(s, e), "transactions": lambda c, s, e, o: c.purchases(s, e)},
    "square": {"daily_sales": lambda c, s, e, o: c.daily_sales(s, e, o.get("location_id")),
               "payouts": lambda c, s, e, o: c.payouts(s, e, o.get("location_id")),
               "item_sales": lambda c, s, e, o: c.item_sales(s, e, o.get("location_ids") or [l["id"] for l in c.locations()]),
               "locations": lambda c, s, e, o: c.locations()},
    "shopify": {"order_lines": lambda c, s, e, o: c.order_lines(s, e), "inventory": lambda c, s, e, o: c.inventory()},
    "stripe": {"payouts": lambda c, s, e, o: c.payouts(s, e), "open_invoices": lambda c, s, e, o: c.open_invoices(),
               "fees": lambda c, s, e, o: c.fees(s, e)},
}


def status():
    """Which live connectors have credentials set (names only - never values)."""
    return {name: {"configured": all(os.environ.get(v) for v in env) or
                   (name == "quickbooks" and all(os.environ.get(v) for v in env[:3]) and
                    (_secrets_dir() / "qbo_refresh_token").exists()),
                   "env_vars": env, "datasets": sorted(DATASETS[name])}
            for name, (_, env) in SYSTEMS.items()}


def pull(system: str, dataset: str, start: str = "", end: str = "", options: dict | None = None, transport=http):
    if system not in SYSTEMS:
        raise ValueError(f"unknown system {system}")
    if dataset not in DATASETS[system]:
        raise ValueError(f"{system} datasets: {sorted(DATASETS[system])}")
    client = SYSTEMS[system][0](transport=transport)
    return DATASETS[system][dataset](client, start, end, options or {})
