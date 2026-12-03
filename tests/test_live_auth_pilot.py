"""Live connectors (fake HTTP), OAuth login (real JWTs + real HTTP server), measured pilot."""
import asyncio
import json
import os
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

import pytest

from openworks.platform import live, pilot
from openworks.platform.db import connect

ROOT = Path(__file__).resolve().parent.parent


# ------------------------------------------------------------------ fake transport
class Fake:
    def __init__(self, routes):
        self.routes, self.calls = routes, []

    def __call__(self, method, url, headers=None, body=None, retries=3):
        self.calls.append((method, url, headers, body))
        for key, resp in self.routes:
            if key in url:
                r = resp(method, url, body) if callable(resp) else resp
                return 200, {}, r
        raise AssertionError(f"unexpected call {method} {url}")


@pytest.fixture
def env(monkeypatch, tmp_path):
    monkeypatch.setenv("OPENWORKS_DATA", str(tmp_path))
    for k, v in {"QBO_CLIENT_ID": "cid", "QBO_CLIENT_SECRET": "sec", "QBO_REALM_ID": "123", "QBO_REFRESH_TOKEN": "r1",
                 "SQUARE_ACCESS_TOKEN": "sq", "SHOPIFY_SHOP": "demo.myshopify.com", "SHOPIFY_ACCESS_TOKEN": "sh",
                 "STRIPE_API_KEY": "rk_test_x"}.items():
        monkeypatch.setenv(k, v)
    return tmp_path


def test_quickbooks_refresh_rotates_and_paginates(env):
    page = {"n": 0}

    def query(m, url, b):
        page["n"] += 1
        rows = [{"DocNumber": str(i), "CustomerRef": {"name": "Smith"}, "Balance": "100", "TxnDate": "2026-11-01",
                 "DueDate": "2026-12-01", "TotalAmt": "100"} for i in range(500 if page["n"] == 1 else 3)]
        return {"QueryResponse": {"Invoice": rows, "startPosition": 1, "maxResults": len(rows)}}

    f = Fake([("oauth2/v1/tokens", {"access_token": "a1", "expires_in": 3600, "refresh_token": "r2"}), ("/query", query)])
    rows = live.pull("quickbooks", "open_invoices", transport=f)
    assert len(rows) == 503 and rows[0]["customer"] == "Smith" and rows[0]["amount"] == 100.0
    assert (env / "secrets" / "qbo_refresh_token").read_text() == "r2"           # rotated token kept
    assert sum(1 for c in f.calls if "tokens" in c[1]) == 1                       # token reused across pages


def test_quickbooks_rejects_non_select(env):
    with pytest.raises(live.ReadOnlyViolation):
        live.QuickBooks(transport=Fake([])).query("UPDATE Invoice SET Balance = 0")


def test_square_daily_sales_cash_vs_card(env):
    pays = {"payments": [
        {"status": "COMPLETED", "amount_money": {"amount": 1250}, "source_type": "CASH", "location_id": "L1", "created_at": "2026-11-01T15:00:00Z"},
        {"status": "COMPLETED", "amount_money": {"amount": 4000}, "source_type": "CARD", "location_id": "L1", "created_at": "2026-11-01T16:00:00Z"},
        {"status": "FAILED", "amount_money": {"amount": 999}, "source_type": "CARD", "location_id": "L1", "created_at": "2026-11-01T17:00:00Z"}]}
    f = Fake([("/payments", pays)])
    rows = live.pull("square", "daily_sales", "2026-11-01", "2026-11-01", transport=f)
    assert rows == [{"location": "L1", "date": "2026-11-01", "cash": 12.5, "card": 40.0}]
    assert f.calls[0][2]["Square-Version"]


def test_square_cursor_pagination(env):
    calls = {"n": 0}

    def payouts(m, url, b):
        calls["n"] += 1
        if calls["n"] == 1:
            return {"payouts": [{"location_id": "L1", "arrival_date": "2026-11-02", "amount_money": {"amount": 100}, "status": "PAID"}], "cursor": "c2"}
        assert "cursor=c2" in url
        return {"payouts": [{"location_id": "L1", "arrival_date": "2026-11-03", "amount_money": {"amount": 200}, "status": "PAID"}]}

    rows = live.pull("square", "payouts", "2026-11-01", "2026-11-30", transport=Fake([("/payouts", payouts)]))
    assert [r["amount"] for r in rows] == [1.0, 2.0]


def test_shopify_blocks_mutations_and_reads_orders(env):
    with pytest.raises(live.ReadOnlyViolation):
        live.Shopify(transport=Fake([])).gql("mutation { productDelete(input:{id:\"1\"}) { deletedProductId } }")
    data = {"data": {"orders": {"pageInfo": {"hasNextPage": False, "endCursor": None}, "edges": [{"node": {
        "name": "#1001", "createdAt": "2026-11-05T10:00:00Z", "lineItems": {"edges": [{"node": {
            "sku": "MUG-01", "quantity": 2, "originalUnitPriceSet": {"shopMoney": {"amount": "18.00"}}}}]}}}]}}}
    rows = live.pull("shopify", "order_lines", "2026-11-01", "2026-11-30", transport=Fake([("graphql.json", data)]))
    assert rows == [{"date": "2026-11-05", "order": "#1001", "sku": "MUG-01", "qty": 2, "price": 18.0}]


def test_stripe_open_invoices_and_pagination(env):
    calls = {"n": 0}

    def inv(m, url, b):
        calls["n"] += 1
        row = {"id": f"in_{calls['n']}", "number": f"A-{calls['n']}", "customer_name": "Lane Cafe", "created": 1764547200,
               "due_date": 1765152000, "amount_remaining": 34000, "hosted_invoice_url": "https://invoice.stripe.com/x"}
        return {"data": [row], "has_more": calls["n"] == 1}

    f = Fake([("/invoices", inv)])
    rows = live.pull("stripe", "open_invoices", transport=f)
    assert len(rows) == 2 and rows[0]["amount"] == 340.0 and rows[0]["pay_link"].startswith("https://")
    assert "starting_after=in_1" in f.calls[1][1]


def test_missing_credentials_are_reported_not_crashing(monkeypatch):
    monkeypatch.delenv("SQUARE_ACCESS_TOKEN", raising=False)
    with pytest.raises(live.NotConfigured):
        live.pull("square", "locations", transport=Fake([]))


def test_status_never_returns_secret_values(env):
    s = json.dumps(live.status())
    assert "rk_test_x" not in s and "sq\"" not in s


# ------------------------------------------------------------------ OAuth
def _rsa_and_token(claims):
    jwt = pytest.importorskip("jwt")
    from cryptography.hazmat.primitives.asymmetric import rsa
    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    token = jwt.encode(claims, key, algorithm="RS256", headers={"kid": "k1"})

    class FakeJWKS:
        def get_signing_key_from_jwt(self, t):
            return type("K", (), {"key": key.public_key()})()
    return token, FakeJWKS()


def _cfg():
    from openworks.platform.auth import AuthConfig
    return AuthConfig(mode="oauth", issuer="https://idp.example.com/", audience="https://ow.example.com/mcp",
                      jwks_url="https://idp.example.com/.well-known/jwks.json", resource_url="https://ow.example.com/mcp")


def test_jwt_verifier_accepts_valid_rejects_bad():
    from openworks.platform.auth import JWTVerifier
    now = int(time.time())
    good = {"iss": "https://idp.example.com/", "aud": "https://ow.example.com/mcp", "exp": now + 600, "sub": "owner",
            "scope": "openworks:read openworks:approve"}
    tok, jwks = _rsa_and_token(good)
    v = JWTVerifier(_cfg(), jwk_client=jwks)
    at = asyncio.run(v.verify_token(tok))
    assert at and "openworks:approve" in at.scopes and at.subject == "owner"
    for bad in ({**good, "aud": "https://evil.example.com"}, {**good, "iss": "https://other/"},
                {**good, "exp": now - 10}, {**good, "scope": "profile"}):
        t2, jw2 = _rsa_and_token(bad)
        assert asyncio.run(JWTVerifier(_cfg(), jwk_client=jw2).verify_token(t2)) is None


def test_misconfigured_oauth_refuses_to_start():
    from openworks.platform.auth import AuthConfig, server_auth
    with pytest.raises(SystemExit):
        server_auth(AuthConfig(mode="oauth"))
    with pytest.raises(SystemExit):
        server_auth(AuthConfig(mode="token", dev_token="short"))


def test_public_bind_without_login_refused():
    from openworks.platform.auth import safe_to_bind
    assert safe_to_bind("127.0.0.1", "none") and not safe_to_bind("0.0.0.0", "none") and safe_to_bind("0.0.0.0", "oauth")


def _free_port():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); p = s.getsockname()[1]; s.close(); return p


def test_http_server_requires_token(tmp_path):
    port, token = _free_port(), "t" * 40
    env = dict(os.environ, OPENWORKS_AUTH_MODE="token", OPENWORKS_DEV_TOKEN=token, OPENWORKS_DB=str(tmp_path / "x.db"),
               OPENWORKS_PUBLIC_URL=f"http://127.0.0.1:{port}/mcp", PYTHONPATH=str(ROOT))
    proc = subprocess.Popen([sys.executable, "-m", "openworks.server", "--http", "--port", str(port)], env=env, cwd=str(ROOT),
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
            "protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "t", "version": "1"}}}).encode()
        hdr = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}

        def post(h):
            req = urllib.request.Request(f"http://127.0.0.1:{port}/mcp", data=body, headers=h, method="POST")
            try:
                with urllib.request.urlopen(req, timeout=5) as r:
                    return r.status
            except urllib.error.HTTPError as e:
                return e.code
        for _ in range(60):
            try:
                st = post(hdr); break
            except (urllib.error.URLError, ConnectionError):
                time.sleep(0.25)
        assert st == 401
        assert post({**hdr, "Authorization": "Bearer wrong" + "x" * 30}) == 401
        assert post({**hdr, "Authorization": f"Bearer {token}"}) == 200
    finally:
        proc.terminate(); proc.wait(5)


# ------------------------------------------------------------------ pilot
def test_pilot_before_after_and_consent():
    conn = connect(":memory:")
    pid = pilot.start(conn, "Smith Electric", "electrical contractor", "06 Trades Estimating",
                      [{"name": "hours from visit to quote", "unit": "hours", "better": "lower"},
                       {"name": "win rate", "unit": "%", "better": "higher"}], started="2026-12-04")
    pilot.measure(conn, pid, "baseline", {"hours from visit to quote": 26, "win rate": 30}, "last 10 quotes from email timestamps")
    r = pilot.results(conn, pid)
    assert not r["complete"]
    pilot.measure(conn, pid, "after", {"hours from visit to quote": 4, "win rate": 40}, "last 10 quotes from email timestamps")
    r = pilot.results(conn, pid)
    rows = {x["metric"]: x for x in r["rows"]}
    assert r["complete"] and rows["hours from visit to quote"]["improved"] and rows["win rate"]["change_pct"] == 33.3
    md = pilot.report_markdown(conn, pid)
    assert "electrical contractor" in md and "Smith Electric" not in md and "Not cleared" in md
    pilot.set_consent(conn, pid, True, "Smith Electric")
    assert "Smith Electric" in pilot.report_markdown(conn, pid)


def test_pilot_rejects_unknown_metric():
    conn = connect(":memory:")
    pid = pilot.start(conn, "X", "cafe", "17", [{"name": "prime cost", "unit": "%", "better": "lower"}])
    with pytest.raises(ValueError):
        pilot.measure(conn, pid, "baseline", {"covers": 10})
