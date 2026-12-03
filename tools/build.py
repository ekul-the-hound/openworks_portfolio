"""Generate every workflow folder (owner guide, skill, demo data, evals) and both plugin bundles.

    python tools/build.py

Workflow folders are written to the repo root; plugin bundles to dist/.
Plugin layout follows OpenAI's portable Agent Plugins 1.0 format (root plugin.json + mcp.json + skills/)
and Claude's format (.claude-plugin/plugin.json + .mcp.json + skills/).
"""
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
from spec import WORKFLOWS as GENERAL          # noqa: E402
from spec_hs import HS                         # noqa: E402
from demo import DEMO, EVALS, HEADER           # noqa: E402
from demo_hs import DEMO_HS, EVALS_HS          # noqa: E402
import guide as G                              # noqa: E402

VERSION = "1.1.0"
PLUGIN_NAME = "openworks-workflow-kit"
SCHEMA_PLUGIN = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
SCHEMA_MCP = "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json"

# which business systems each general workflow reads
SYSTEMS_BY_MODULE = {
    "farm": ["pos_payments"], "bookkeeper": ["accounting"], "receivables": ["accounting", "online_payments"],
    "ads": ["pos_payments", "ecommerce"], "content": ["pos_payments", "ecommerce"], "trades": ["accounting"],
    "matching": ["accounting"], "freight": ["ecommerce"], "vendors": ["accounting", "pos_payments"],
    "inventory": ["pos_payments", "ecommerce"], "cashrec": ["pos_payments", "accounting"], "pricing": ["pos_payments"],
    "prospecting": [], "leads": [], "knowledge": [], "scheduling": ["pos_payments"],
}
for w in GENERAL:
    w.setdefault("systems", SYSTEMS_BY_MODULE.get(w["module"], []))
for w in HS:
    if w["name"] in ("hs-gym-trainer-ops", "hs-fitness-churn", "hs-law-firm-trust"):
        w["systems"] = list(dict.fromkeys(w["systems"] + ["online_payments"]))
ALL = GENERAL + HS
DEMO_ALL = {**DEMO, **DEMO_HS}
EVALS_ALL = {**EVALS, **EVALS_HS}

SYSTEM_TEXT = {
    "accounting": ("QuickBooks Online", "the **Intuit QuickBooks** plugin (ChatGPT) or **QuickBooks** connector (Claude)",
                   "P&L, A/R Aging Detail, Transaction Detail exports", "draft-only: the AI never posts entries"),
    "pos_payments": ("Square", "Square's remote MCP server `https://mcp.squareup.com/mcp` (sign in with Square)",
                     "Transactions, Item Sales and Payouts exports", "read scopes only; anything that changes Square needs approval"),
    "ecommerce": ("Shopify", "the **Shopify** plugin (ChatGPT) or connector (Claude); approve the access level in Shopify admin",
                  "Orders, Products and Inventory exports", "read scopes only; never hand-make API tokens for AI tools"),
    "online_payments": ("Stripe", "a Stripe connector if your workspace has one", "Payouts and Invoices exports",
                        "restricted read-only key; no charges or refunds by AI"),
}


def bullets(xs):
    return "\n".join(f"- {x}" for x in xs)


def data_sources(w):
    if not w["systems"]:
        return "- Inputs come from the owner's email, documents or a Sheet. Ask for them if missing."
    lines = []
    for s in w["systems"]:
        name, official, csv, _ = SYSTEM_TEXT[s]
        lines.append(f"- **{name}:** if its official connector is available in this chat, use it. Otherwise, if `live_status` "
                     f"shows it configured, use `live_pull`. Otherwise ask for CSV exports ({csv}).")
    return "\n".join(lines)


def skill_md(w):
    desc = (f"{w['title']}: {w['tagline']} Use when a small-business owner asks about this, or when the scheduled "
            f"{w['title']} agent runs.")[:1024]
    return f"""---
name: {w['name']}
description: {desc}
metadata:
  kit: {PLUGIN_NAME}
  version: "{VERSION}"
---

# {w['title']}

## Goal
{w['tagline']}

## Data sources (try in order)
{data_sources(w)}

## Before you start
- Confirm the business and period. Needed: {'; '.join(w['needs'])}.
- Do all math with the OpenWorks tools ({', '.join(w['tools'])}), not in your head.

## Steps
{chr(10).join(f"{i}. {s}" for i, s in enumerate(w['steps'], 1))}

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
{bullets(w['approvals'])}
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: {w['data']}
"""


CONNECT_SKILL = f"""---
name: connect-business-systems
description: Set up the OpenWorks kit for a business - pick QuickBooks, Square or Shopify connections (official connector, kit adapter or CSV), check eligibility and confirm approval rules. Use right after installing the plugin or when a workflow says a system isn't connected.
metadata:
  kit: {PLUGIN_NAME}
---

# Connect business systems

1. Ask what the business uses for **accounting** (QuickBooks Online, Xero, spreadsheet), **POS/payments** (Square, Toast, Clover) and **online store** (Shopify, Square Online, none).
2. Call `connections_status` (which system each slot uses) and `live_status` (which live API keys are set).
3. For each system, recommend the **official connector first**:
   - QuickBooks Online: ChatGPT → Plugins → search "Intuit QuickBooks" → Connect (U.S. only). Claude → Connectors → QuickBooks.
   - Square: remote MCP `https://mcp.squareup.com/mcp`, sign in with Square. Ask for read access only.
   - Shopify: install the Shopify plugin/connector; the owner approves the access level in Shopify admin.
   - Stripe: a Stripe connector if offered; otherwise a restricted read-only key (rk_live_...) for the live API.
4. For scheduled runs without a chat open, use the **live API**: keys go in the private `.env` file (never in chat) - walk the owner through 00-connect-your-systems/OWNER_GUIDE.md. Test with `live_pull`.
5. Otherwise use **CSV exports**. Tell the owner exactly which reports to export (see `connections_status` → adapters → csv) and where to save them (`connections.json` → csv paths).
6. Help them fill `connections.json` (copied from `connections.example.json`). **Never** put passwords, tokens or account numbers in it.
7. Confirm the approval rules: nothing is sent, posted, paid or changed without the owner's approval.
8. Optional: call `check_eligibility` for the OpenWorks program (independent U.S. business; not SaaS, VC- or PE-backed).
"""


def build_folders():
    ref = G.tool_reference()
    for w in ALL:
        d = ROOT / w["slug"]
        sk = d / "skills" / w["name"]
        sk.mkdir(parents=True, exist_ok=True)
        (d / "demo-data").mkdir(exist_ok=True)
        (d / "evals").mkdir(exist_ok=True)
        (d / "OWNER_GUIDE.md").write_text(G.guide(w, DEMO_ALL[w["slug"]], ref, hs="-hs-" in w["slug"]), encoding="utf-8")
        (sk / "SKILL.md").write_text(skill_md(w), encoding="utf-8")
        (d / "demo-data" / "demo.json").write_text(json.dumps(DEMO_ALL[w["slug"]], indent=2, ensure_ascii=False), encoding="utf-8")
        (d / "evals" / f"test_{w['name'].replace('-', '_')}.py").write_text(HEADER + EVALS_ALL[w["slug"]], encoding="utf-8")
    # 00: connection setup folder
    c = ROOT / "00-connect-your-systems"
    (c / "skills" / "connect-business-systems").mkdir(parents=True, exist_ok=True)
    (c / "skills" / "connect-business-systems" / "SKILL.md").write_text(CONNECT_SKILL, encoding="utf-8")
    refs = c / "skills" / "connect-business-systems" / "references"
    refs.mkdir(exist_ok=True)
    shutil.copy(ROOT / "connections.example.json", refs / "connections.example.json")


def write_json(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2) + "\n", encoding="utf-8")


def build_plugins():
    dist = ROOT / "dist"
    if dist.exists():
        shutil.rmtree(dist)
    desc = ("37 small-business AI workflows (16 general + 21 for Hot Springs, AR business types) with live QuickBooks, Square, "
            "Shopify and Stripe connectors, OAuth login for the remote server, a measured-pilot kit and owner approval on every action.")
    for target in ("chatgpt-plugin", "claude-plugin"):
        p = dist / target
        for w in ALL:
            shutil.copytree(ROOT / w["slug"] / "skills" / w["name"], p / "skills" / w["name"])
        shutil.copytree(ROOT / "00-connect-your-systems" / "skills" / "connect-business-systems",
                        p / "skills" / "connect-business-systems")
        shutil.copytree(ROOT / "openworks", p / "server" / "openworks",
                        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        shutil.copy(ROOT / "requirements.txt", p / "server" / "requirements.txt")

    # --- ChatGPT / Codex: portable Agent Plugins 1.0 (root plugin.json + mcp.json + skills/)
    p = dist / "chatgpt-plugin"
    write_json(p / "plugin.json", {
        "$schema": SCHEMA_PLUGIN,
        "name": PLUGIN_NAME,
        "version": VERSION,
        "description": desc,
        "author": {"name": "Luke Brunson"},
        "homepage": "https://github.com/ekul-the-hound/openworks_portfolio",
        "repository": "https://github.com/ekul-the-hound/openworks_portfolio",
        "license": "MIT",
        "keywords": ["small-business", "quickbooks", "square", "shopify", "hot-springs", "workflows"],
        "extensions": {"com.openai": {
            "onboardingSkill": "./skills/connect-business-systems/SKILL.md",
            "interface": {
                "displayName": "OpenWorks Workflow Kit",
                "shortDescription": "37 owner-run AI workflows for small businesses",
                "longDescription": desc,
                "developerName": "Luke Brunson",
                "category": "Productivity",
                "capabilities": ["Read", "Write"],
                "websiteURL": "https://github.com/ekul-the-hound/openworks_portfolio",
                "defaultPrompt": ["Use the OpenWorks kit to connect my QuickBooks and Square.",
                                  "Run this week's restaurant prime-cost plan for Derby week."],
                "brandColor": "#10A37F"}}}})
    write_json(p / "mcp.json", {
        "$schema": SCHEMA_MCP,
        "mcpServers": {"openworks": {
            "type": "stdio", "command": "python", "args": ["-m", "openworks.server"],
            "env": {"PYTHONPATH": "${PLUGIN_ROOT}/server", "OPENWORKS_DB": "${PLUGIN_DATA}/openworks.db",
                    "OPENWORKS_DATA": "${PLUGIN_DATA}"}}}})
    # hosted variant for ChatGPT on the web: swap this in as mcp.json once the server is deployed with OAuth
    write_json(p / "mcp.remote.example.json", {
        "$schema": SCHEMA_MCP,
        "mcpServers": {"openworks": {
            "type": "streamable-http", "url": "https://YOUR-HOST/mcp",
            "extensions": {"com.openai": {"auth": {
                "type": "oauth", "client": {"mode": "dcr"},
                "authorizationUrl": "https://YOUR-TENANT.us.auth0.com/authorize",
                "tokenUrl": "https://YOUR-TENANT.us.auth0.com/oauth/token",
                "baseScopes": ["openworks:read"]}}}}}})

    # --- Claude: .claude-plugin/plugin.json + .mcp.json + skills/
    p = dist / "claude-plugin"
    write_json(p / ".claude-plugin" / "plugin.json", {
        "name": PLUGIN_NAME, "version": VERSION, "description": desc,
        "author": {"name": "Luke Brunson"}, "homepage": "https://github.com/ekul-the-hound/openworks_portfolio",
        "license": "MIT", "keywords": ["small-business", "quickbooks", "square", "shopify"]})
    write_json(p / ".mcp.json", {"mcpServers": {"openworks": {
        "command": "python", "args": ["-m", "openworks.server"],
        "env": {"PYTHONPATH": "${CLAUDE_PLUGIN_ROOT}/server", "OPENWORKS_DB": "${CLAUDE_PLUGIN_DATA}/openworks.db",
                "OPENWORKS_DATA": "${CLAUDE_PLUGIN_DATA}"}}}})

    # --- repo-level marketplaces so the plugins can be installed straight from this repo
    write_json(ROOT / ".claude-plugin" / "marketplace.json", {
        "name": "openworks", "owner": {"name": "Luke Brunson"},
        "plugins": [{"name": PLUGIN_NAME, "source": "./dist/claude-plugin", "description": desc, "version": VERSION}]})
    write_json(ROOT / ".agents" / "plugins" / "marketplace.json", {
        "name": "openworks",
        "plugins": [{"name": PLUGIN_NAME, "source": {"path": "./dist/chatgpt-plugin"},
                     "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
                     "category": "Productivity"}]})


NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def validate():
    """Checks from the Agent Skills spec + plugin layout rules."""
    errs = []
    for skill in (ROOT / "dist" / "chatgpt-plugin" / "skills").glob("*/SKILL.md"):
        txt = skill.read_text(encoding="utf-8")
        m = re.search(r"^name: (.+)$", txt, re.M)
        d = re.search(r"^description: (.+)$", txt, re.M)
        name = m.group(1).strip() if m else ""
        if not NAME_RE.match(name) or len(name) > 64 or name != skill.parent.name:
            errs.append(f"bad skill name: {skill}")
        if any(x in name for x in ("claude", "anthropic")):
            errs.append(f"reserved word in name: {name}")
        if not d or not (1 <= len(d.group(1)) <= 1024):
            errs.append(f"bad description: {skill}")
        if len(txt.splitlines()) > 500:
            errs.append(f"skill too long: {skill}")
    pj = json.loads((ROOT / "dist" / "chatgpt-plugin" / "plugin.json").read_text())
    allowed = {"$schema", "name", "version", "description", "author", "homepage", "repository", "license", "keywords", "extensions"}
    if set(pj) - allowed:
        errs.append(f"non-portable top-level fields: {set(pj) - allowed}")
    mj = json.loads((ROOT / "dist" / "chatgpt-plugin" / "mcp.json").read_text())
    if "$schema" not in mj or any("type" not in s for s in mj["mcpServers"].values()):
        errs.append("mcp.json needs $schema and a transport type per server")
    for k, v in pj["extensions"]["com.openai"].items():
        if isinstance(v, str) and not v.startswith("./"):
            errs.append(f"path must start with ./ : {k}")
    return errs


if __name__ == "__main__":
    build_folders()
    build_plugins()
    problems = validate()
    print(f"Built {len(ALL)} workflow folders + connection setup + dist/chatgpt-plugin + dist/claude-plugin")
    print("Validation:", "OK" if not problems else problems)
    sys.exit(1 if problems else 0)
