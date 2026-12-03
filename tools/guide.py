"""Detailed OWNER_GUIDE.md generator. Every guide gets the same structure; content comes from the
workflow spec, its demo data (input formats) and the live MCP server (tool reference)."""
import asyncio
import json
import os

PLUGIN = "openworks-workflow-kit"

SYS = {
    "accounting": {
        "name": "QuickBooks Online",
        "official": ["ChatGPT: **Plugins** (left sidebar) → search **Intuit QuickBooks** → **Connect** → sign in to Intuit → pick the company → **Allow**. (U.S. QuickBooks Online only.)",
                     "Claude: **Settings → Connectors** → **QuickBooks** → **Connect** → sign in → **Allow**."],
        "live": "`QBO_CLIENT_ID`, `QBO_CLIENT_SECRET`, `QBO_REFRESH_TOKEN`, `QBO_REALM_ID` in your `.env` (how to get them: [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md#quickbooks-online)). Then ask: *\"live_pull quickbooks open_invoices\"* (also `bills`, `deposits`, `transactions`).",
        "csv": "QuickBooks → **Reports** → search the report (*A/R Aging Detail*, *Profit and Loss*, *Transaction Detail by Account*) → set the dates → **Export** (top-right icon) → **Export to CSV/Excel**.",
        "rule": "Draft-only. The AI never posts entries or sends invoices."},
    "pos_payments": {
        "name": "Square",
        "official": ["ChatGPT/Claude: add a custom connector with URL `https://mcp.squareup.com/mcp` → **Sign in with Square** → approve **read** access only."],
        "live": "`SQUARE_ACCESS_TOKEN` in `.env` ([how](../00-connect-your-systems/OWNER_GUIDE.md#square)). Then: *\"live_pull square daily_sales from 2026-11-01 to 2026-11-30\"* (also `payouts`, `item_sales`, `locations`).",
        "csv": "Square Dashboard → **Transactions** → set dates → **Export** → **Transactions CSV**. Item sales: **Reports → Item sales → Export**. Deposits: **Balance → Transfers → Export**.",
        "rule": "Read scopes only. Nothing changes in Square without approval."},
    "ecommerce": {
        "name": "Shopify",
        "official": ["ChatGPT: **Plugins** → **Shopify** → **Connect**. Claude: **Connectors → Shopify**. Then approve the access level in Shopify admin (read-only is enough)."],
        "live": "`SHOPIFY_SHOP` + `SHOPIFY_ACCESS_TOKEN` in `.env` ([how](../00-connect-your-systems/OWNER_GUIDE.md#shopify)). Then: *\"live_pull shopify order_lines from 2026-11-01 to 2026-11-30\"* (also `inventory`).",
        "csv": "Shopify admin → **Orders** → **Export** → *All orders*, CSV. Products: **Products → Export**.",
        "rule": "Read scopes only. Don't create tokens for AI tools outside the steps in the connection guide."},
    "online_payments": {
        "name": "Stripe",
        "official": ["If your ChatGPT/Claude workspace lists a **Stripe** connector, connect it with read access."],
        "live": "`STRIPE_API_KEY` = a **restricted, read-only** key in `.env` ([how](../00-connect-your-systems/OWNER_GUIDE.md#stripe)). Then: *\"live_pull stripe open_invoices\"* (also `payouts`, `fees`).",
        "csv": "Stripe Dashboard → **Invoices** (or **Balance → Payouts**) → filter → **Export** → CSV.",
        "rule": "Restricted read-only key. Refunds and charges are never made by the AI."},
}

TROUBLE = [
    ("The skill doesn't show up in ChatGPT", "Make sure the plugin is installed and enabled for this chat (**+** → plugins), and that you're in a Business workspace. Start a new chat after installing."),
    ("\"Missing environment variables …\"", "Live connector keys aren't set. Add them to `%USERPROFILE%\\openworks-data\\.env` and restart the server, or use CSV exports instead."),
    ("The AI does the math itself instead of calling the tools", "Say: *\"Use the OpenWorks tools for every number.\"* The skill already asks for this. Usually the server isn't connected; check with *\"run connections_status\"*."),
    ("Numbers look wrong", "Check the export's date range and that columns match the input table above. Run the demo first to confirm the setup works."),
    ("Something was sent that shouldn't have been", "Nothing in the kit sends anything. Check whether another app or automation did it. Approvals and their history are listed with *\"list pending approvals\"* and in the audit log."),
    ("ChatGPT says the server needs login", "You're using the web/remote server. Follow [docs/REMOTE_SERVER_AND_LOGIN.md](../docs/REMOTE_SERVER_AND_LOGIN.md)."),
]


def tool_reference():
    """{tool_name: (description, {param: type})} from the real server."""
    os.environ.setdefault("OPENWORKS_DB", ":memory:")
    from openworks import server
    out = {}
    for t in asyncio.run(server.mcp.list_tools()):
        props = (t.input_schema or {}).get("properties", {})
        req = set((t.input_schema or {}).get("required", []))
        params = {k: (v.get("type") or "/".join(x.get("type", "?") for x in v.get("anyOf", [])) or "any") + ("" if k in req else " (optional)")
                  for k, v in props.items()}
        out[t.name] = ((t.description or "").strip(), params)
    return out


def _example(v):
    s = json.dumps(v, ensure_ascii=False)
    return s if len(s) <= 90 else s[:87] + "…"


def _kind(v):
    if isinstance(v, list):
        if v and isinstance(v[0], dict):
            return f"list of records with fields: `{'`, `'.join(v[0].keys())}`"
        return "list"
    if isinstance(v, dict):
        first = next(iter(v.values()), None)
        if isinstance(first, dict):
            return f"map of name → record (`{'`, `'.join(first.keys())}`)"
        return "map of name → value"
    return type(v).__name__.replace("str", "text").replace("float", "number").replace("int", "number")


def input_table(demo: dict):
    rows = ["| Field | What it is | Example (demo data) |", "|---|---|---|"]
    for k, v in demo.items():
        rows.append(f"| `{k}` | {_kind(v)} | `{_example(v)}` |")
    return "\n".join(rows)


def guide(w, demo, tools_ref, hs=False):
    primary, secondary = w["metric"]
    systems = w.get("systems", [])
    sys_names = ", ".join(SYS[s]["name"] for s in systems) or "none (email, documents or a Sheet)"
    local = ("> **Built for Hot Springs, AR.** It uses the shared Hot Springs demand calendar (`hs_demand_calendar`): Oaklawn race days and stakes "
             "for the 2026–27 meet (Arkansas Derby: April 10, 2027), lake season (Memorial Day–Labor Day), the Jan–Feb lull, holidays, and "
             "your own `local-events.csv`.\n\n") if hs else ""
    beyond = (f"\n## How this goes beyond today's tools\n**What's out there now:** {w['current']}\n\n**What this adds:** {w['advanced']}\n"
              if w.get("current") else "")
    comp = f"\n## Compliance notes\n{w['compliance']} These are pointers, not legal advice.\n" if w.get("compliance") else ""

    # ---- connections
    if systems:
        conn = ["## Step 1: Get your data in (pick ONE route per system)",
                "The AI tries these in order: **official connector → live API → CSV export**. Use the first one that works for you.\n"]
        for s in systems:
            d = SYS[s]
            conn += [f"### {d['name']}",
                     "**Route A: official connector (best, about 2 min)**", *[f"- {x}" for x in d["official"]], "",
                     f"**Route B: live API, read-only (about 10 min, for scheduled runs without a chat open)**\n- {d['live']}", "",
                     f"**Route C: CSV export (always works, about 3 min)**\n- {d['csv']}\n- Save it to `%USERPROFILE%\\openworks-data\\exports\\` and put the path in `connections.json`.", "",
                     f"*Rule:* {d['rule']}\n"]
        conn.append("Using **Toast, Clover, Xero, Jobber, Mindbody** or something else? Export the same report from that system and use Route C.\n")
    else:
        conn = ["## Step 1: Get your data in",
                "This workflow doesn't need accounting or POS access. The inputs below come from email, documents or a Google Sheet. "
                "Connect Gmail/Outlook and Google Drive/SharePoint in ChatGPT or Claude (**Connectors**) so the AI can read them, or paste them in.\n"]
    conn_txt = "\n".join(conn)

    # ---- tools
    ref = []
    for t in w["tools"]:
        desc, params = tools_ref.get(t, ("", {}))
        ptxt = ", ".join(f"`{k}` ({v})" for k, v in params.items()) or "no inputs"
        ref.append(f"| `{t}` | {desc.splitlines()[0] if desc else ''} | {ptxt} |")
    tools_txt = "| Tool | What it does | Inputs |\n|---|---|---|\n" + "\n".join(ref)

    agent_instructions = (f"You run the \"{w['title']}\" workflow for this business on schedule ({w['schedule']}). "
                          f"Use the {w['name']} skill and the OpenWorks tools for every number. "
                          f"Get data from {sys_names} using connections_status to pick the route. "
                          "Produce: a one-sentence summary, a table of key numbers, and the items waiting for approval. "
                          "Never send, post, pay or change anything yourself. Queue it for the owner's approval. "
                          "If data is missing or thin, say exactly what's missing.")

    steps = "\n".join(f"{i}. {s}" for i, s in enumerate(w["steps"], 1))
    needs = "\n".join(f"- [ ] {n}" for n in w["needs"])
    approvals = "\n".join(f"- {a}" for a in w["approvals"])
    workshop = "\n".join(f"{i}. {s}" for i, s in enumerate(w["workshop"], 1))
    trouble = "\n".join(f"| {a} | {b} |" for a, b in TROUBLE)
    metric_names = f'"{primary}", "{secondary}"'

    return f"""# {w['title']}

**{w['tagline']}**

{local}| | |
|---|---|
| **Who it's for** | {w['who']} |
| **Time to set up** | about 5 minutes with demo data · 15–30 minutes on your own data |
| **Runs on** | ChatGPT Business (plugin + Workspace Agent) or Claude (plugin / connector) |
| **Reads from** | {sys_names} |
| **Schedule** | {w['schedule']} |
| **Main result** | {primary} |

**Contents:** [Problem](#the-problem) · [Quick start](#5-minute-quick-start-demo-data) · [Checklist](#before-you-start-checklist) · [Data](#step-1-get-your-data-in-pick-one-route-per-system) · [Install](#step-2-install-the-plugin) · [Schedule](#step-3-put-it-on-a-schedule) · [First run](#step-4-first-run-on-your-data) · [Routine](#weekly-routine) · [Approvals](#what-never-happens-automatically) · [Prompts](#prompts-you-can-copy) · [Inputs](#input-format) · [Measure](#measure-the-result-pilot) · [Troubleshooting](#troubleshooting) · [Tools](#tool-reference)

## The problem
{w['problem']}

## What you get
{w['weekly']}
{beyond}{comp}
## 5-minute quick start (demo data)
Try it on the fictional demo business first, so you know the setup works before touching real accounts.

1. **Install once** (PowerShell):
   ```powershell
   git clone https://github.com/ekul-the-hound/openworks_portfolio D:\\openworks
   cd D:\\openworks
   powershell -ExecutionPolicy Bypass -File .\\setup.ps1
   ```
2. **Check this workflow** passes its tests:
   ```powershell
   .\\.venv\\Scripts\\Activate.ps1
   pytest {w['slug']} -v
   ```
3. **Connect the server to your AI app** (pick one):
   - *Claude Desktop:* add the `openworks` block from the main README to `%APPDATA%\\Claude\\claude_desktop_config.json`, then restart Claude.
   - *ChatGPT desktop app:* open the `D:\\openworks` folder in the app (it reads `.agents/plugins/marketplace.json`) and enable **{PLUGIN}**.
   - *ChatGPT on the web:* see [docs/REMOTE_SERVER_AND_LOGIN.md](../docs/REMOTE_SERVER_AND_LOGIN.md).
4. **Paste this prompt:**
   > {w['demo_prompt']}

   You should get a one-sentence answer, a table of numbers, and any items waiting for approval. Nothing is sent anywhere.

## Before you start (checklist)
- [ ] Owner is present and can sign in to their own accounts
- [ ] ChatGPT **Business** workspace (OpenWorks businesses get 3 months free) or Claude Pro/Team/Enterprise
- [ ] Python 3.10+ installed (only for the local server; not needed with a hosted server)
{needs}
- [ ] `connections.example.json` copied to `%USERPROFILE%\\openworks-data\\connections.json`
- [ ] Before/after numbers written down (see [Measure the result](#measure-the-result-pilot))

{conn_txt}
## Step 2: Install the plugin
**ChatGPT (Business)**
1. An admin turns on developer mode: **Workspace settings → Permissions & roles → Developer mode / custom MCP**.
2. You: **Settings → Apps → Advanced settings → Developer mode ON**.
3. Desktop: open `D:\\openworks` in the ChatGPT desktop app and enable **{PLUGIN}** when prompted. Web: **Plugins → + → Add custom MCP server** with your hosted URL ([login guide](../docs/REMOTE_SERVER_AND_LOGIN.md)).
4. Start a new chat, then **+** → turn on **{PLUGIN}**. Type *"use the {w['name']} skill"* to confirm it loads.

**Claude**
1. Claude Code: `/plugin marketplace add D:\\openworks` then `/plugin install {PLUGIN}@openworks`.
2. Claude Desktop: add the MCP block from the main README and upload `skills/{w['name']}/SKILL.md` under **Settings → Capabilities → Skills**.
3. Remote: **Settings → Connectors → Add custom connector** with your hosted URL.

## Step 3: Put it on a schedule
**ChatGPT:** **Agents → New workspace agent**
- **Name:** {w['title']}
- **Schedule:** {w['schedule']}
- **Tools:** {PLUGIN} + the connectors from Step 1
- **Approvals:** require approval for every send, post, payment or change
- **Instructions** (paste):
  ```
  {agent_instructions}
  ```

**Claude:** create a **scheduled task** with the same timing and paste the same instructions.

## Step 4: First run on your data
1. Run it by hand once: *"Run the {w['title']} for this week using my real data."*
2. Compare 2–3 numbers against something the owner already trusts (a bank statement, the POS report).
3. Fix any column or date-range mismatches (see [Input format](#input-format)).
4. Approve or reject the queued items together, so the owner sees how approvals work.

## Weekly routine
{steps}

Typical time: **10–20 minutes** of owner review per run.

## What never happens automatically
{approvals}
- Messages, posts, payments and changes to your systems are only **queued**. The owner approves each one (`list_pending_approvals` → `decide_approval`), and every decision goes in the audit log.
- No passwords, API keys, card or bank numbers are ever typed into the chat.

## Prompts you can copy
- *"Run the {w['title']} for this week."*
- *"Show only what needs my approval."*
- *"Compare this week to last week and explain the biggest change in one sentence."*
- *"Which inputs are missing or look wrong?"*
- *"Start a pilot for this workflow with metrics {metric_names}."*

## Input format
These are the fields the tools expect. The demo file `demo-data/demo.json` has a full example. CSV exports are mapped to these fields automatically or by the AI.

{input_table(demo)}

## Your data
{w['data']}

## Measure the result (pilot)
Write down the "before" numbers on day one and measure the same way afterward. Full method: [pilot/PILOT_PLAN.md](../pilot/PILOT_PLAN.md).

| Measure | Before | After | How measured (same both times) |
|---|---|---|---|
| {primary} | | | |
| {secondary} | | | |

In chat: *"Start a pilot for [business] using workflow \\"{w['title']}\\" with metrics {metric_names}."* Then record "baseline" now and "after" later. *"Show the pilot report"* gives you a before/after table you can share once the owner signs [the consent form](../pilot/CONSENT_FORM.md).

## Troubleshooting
| Problem | Fix |
|---|---|
{trouble}

## Limits
{w['limits'] or 'Results depend on the quality of the exports; start with 4–8 weeks of history.'}

## 60-minute workshop outline (teach the owner to run it alone)
{workshop}

## Tool reference
{tools_txt}

Shared tools available in every workflow: `connections_status`, `live_status`, `live_pull`, `list_pending_approvals`, `decide_approval`, `pilot_start`, `pilot_measure`, `pilot_report`.
"""
