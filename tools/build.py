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

VERSION = "1.1.0"
PLUGIN_NAME = "openworks-workflow-kit"
SCHEMA_PLUGIN = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
SCHEMA_MCP = "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json"

# which business systems each general workflow reads
SYSTEMS_BY_MODULE = {
    "farm": ["pos_payments"], "bookkeeper": ["accounting"], "receivables": ["accounting", "pos_payments"],
    "ads": ["pos_payments", "ecommerce"], "content": ["pos_payments", "ecommerce"], "trades": ["accounting"],
    "matching": ["accounting"], "freight": ["ecommerce"], "vendors": ["accounting", "pos_payments"],
    "inventory": ["pos_payments", "ecommerce"], "cashrec": ["pos_payments", "accounting"], "pricing": ["pos_payments"],
    "prospecting": [], "leads": [], "knowledge": [], "scheduling": ["pos_payments"],
}
for w in GENERAL:
    w.setdefault("systems", SYSTEMS_BY_MODULE.get(w["module"], []))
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
}


def bullets(xs):
    return "\n".join(f"- {x}" for x in xs)


def connections_section(w):
    if not w["systems"]:
        return ("## Connect your systems\nThis workflow doesn't need accounting or POS data. "
                "Its inputs come from email, documents or a Sheet (see *What you need*).\n")
    rows = ["| System | Best: official connector | Fallback: CSV export | Rule |", "|---|---|---|---|"]
    for s in w["systems"]:
        name, official, csv, rule = SYSTEM_TEXT[s]
        rows.append(f"| {name} | {official} | {csv} | {rule} |")
    return ("## Connect your systems\n"
            "Fill in `connections.json` (copy `connections.example.json` from the repo root; see "
            "[00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official "
            "connector first, then this kit's adapter, then CSV exports.\n\n" + "\n".join(rows) +
            "\n\nUsing Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.\n")


def owner_guide(w):
    primary, secondary = w["metric"]
    hs = w["slug"].split("-")[1] == "hs"
    extra = ""
    if w.get("current"):
        extra += f"\n## How this goes beyond today's tools\n**What's out there now:** {w['current']}\n\n**What this adds:** {w['advanced']}\n"
    if w.get("compliance"):
        extra += f"\n## Compliance notes\n{w['compliance']} These are pointers, not legal advice.\n"
    local = ("\n> **Built for Hot Springs, AR.** Uses the shared Hot Springs demand calendar: Oaklawn race days and stakes "
             "(2026–27 meet), lake season, the Jan–Feb lull, holidays and your own local-events list.\n") if hs else ""
    return f"""# {w['title']}

**{w['tagline']}**
{local}
| | |
|---|---|
| Who it's for | {w['who']} |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | {w['schedule']} |
| Connects to | {w['connectors']} |
| Main result to measure | {primary} |

## The problem, in the owner's words
{w['problem']}

## What you get
{w['weekly']}
{extra}
## What you need before you start
{bullets(w['needs'])}

{connections_section(w)}
## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **{PLUGIN_NAME}** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `{w['name']}` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "{w['title']}". Give it the `{w['name']}` skill, set the schedule (**{w['schedule']}**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: {w['schedule']}.

## Try it with the demo data
> {w['demo_prompt']}

The demo business is fictional.

## Run it yourself (the routine)
{chr(10).join(f"{i}. {s}" for i, s in enumerate(w['steps'], 1))}

## What never happens automatically
{bullets(w['approvals'])}

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
{w['data']}

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| {primary} | | |
| {secondary} | | |

## Quality checks (evals)
```powershell
pytest {w['slug']} -v
```

## Limits
{w['limits'] or 'Results depend on the quality of the exports; start with 4–8 weeks of history.'}

## 60-minute workshop outline
{chr(10).join(f"{i}. {s}" for i, s in enumerate(w['workshop'], 1))}

## Tools this workflow uses
{", ".join(f"`{t}`" for t in w['tools'])}
"""


def data_sources(w):
    if not w["systems"]:
        return "- Inputs come from the owner's email, documents or a Sheet. Ask for them if missing."
    lines = []
    for s in w["systems"]:
        name, official, csv, _ = SYSTEM_TEXT[s]
        lines.append(f"- **{name}:** if its official connector is available in this chat, use it. Otherwise use this kit's "
                     f"adapter (`connections_status`). Otherwise ask for CSV exports ({csv}).")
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
2. Call `connections_status` to see what is configured.
3. For each system, recommend the **official connector first**:
   - QuickBooks Online: ChatGPT → Plugins → search "Intuit QuickBooks" → Connect (U.S. only). Claude → Connectors → QuickBooks.
   - Square: remote MCP `https://mcp.squareup.com/mcp`, sign in with Square. Ask for read access only.
   - Shopify: install the Shopify plugin/connector; the owner approves the access level in Shopify admin.
4. If no official connector is possible, use **CSV exports**. Tell the owner exactly which reports to export (see `connections_status` → adapters → csv) and where to save them (`connections.json` → csv paths).
5. Help them fill `connections.json` (copied from `connections.example.json`). **Never** put passwords, tokens or account numbers in it.
6. Confirm the approval rules: nothing is sent, posted, paid or changed without the owner's approval.
7. Optional: call `check_eligibility` for the OpenWorks program (independent U.S. business; not SaaS, VC- or PE-backed).
"""


def build_folders():
    for w in ALL:
        d = ROOT / w["slug"]
        sk = d / "skills" / w["name"]
        sk.mkdir(parents=True, exist_ok=True)
        (d / "demo-data").mkdir(exist_ok=True)
        (d / "evals").mkdir(exist_ok=True)
        (d / "OWNER_GUIDE.md").write_text(owner_guide(w), encoding="utf-8")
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
    desc = ("36 small-business AI workflows (16 general + 20 for Hot Springs, AR business types) with QuickBooks, Square "
            "and Shopify connection slots and owner approval on every action.")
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
                "shortDescription": "36 owner-run AI workflows for small businesses",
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
                "authorizationUrl": "https://YOUR-HOST/oauth/authorize", "tokenUrl": "https://YOUR-HOST/oauth/token",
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
