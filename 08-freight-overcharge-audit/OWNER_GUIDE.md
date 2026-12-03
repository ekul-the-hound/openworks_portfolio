# Freight & Shipping Overcharge Audit

**Check every shipping charge against your contracted rates and file the refunds.**

| | |
|---|---|
| **Who it's for** | E-commerce shops, food producers and distributors shipping parcels or LTL freight. |
| **Time to set up** | about 5 minutes with demo data · 15–30 minutes on your own data |
| **Runs on** | ChatGPT Business (plugin + Workspace Agent) or Claude (plugin / connector) |
| **Reads from** | Shopify |
| **Schedule** | Weekly, Tuesday after invoices post |
| **Main result** | $ refunded per quarter |

**Contents:** [Problem](#the-problem) · [Quick start](#5-minute-quick-start-demo-data) · [Checklist](#before-you-start-checklist) · [Data](#step-1-get-your-data-in-pick-one-route-per-system) · [Install](#step-2-install-the-plugin) · [Schedule](#step-3-put-it-on-a-schedule) · [First run](#step-4-first-run-on-your-data) · [Routine](#weekly-routine) · [Approvals](#what-never-happens-automatically) · [Prompts](#prompts-you-can-copy) · [Inputs](#input-format) · [Measure](#measure-the-result-pilot) · [Troubleshooting](#troubleshooting) · [Tools](#tool-reference)

## The problem
"UPS bills us $9,000 a month. I'm sure some of it is wrong but I can't check thousands of lines."

## What you get
Every carrier invoice compared to your rate card: overcharges, duplicate tracking numbers and missing contract rates, with a claims list and total recoverable.

## 5-minute quick start (demo data)
Try it on the fictional demo business first, so you know the setup works before touching real accounts.

1. **Install once** (PowerShell):
   ```powershell
   git clone https://github.com/ekul-the-hound/openworks_portfolio D:\openworks
   cd D:\openworks
   powershell -ExecutionPolicy Bypass -File .\setup.ps1
   ```
2. **Check this workflow** passes its tests:
   ```powershell
   .\.venv\Scripts\Activate.ps1
   pytest 08-freight-overcharge-audit -v
   ```
3. **Connect the server to your AI app** (pick one):
   - *Claude Desktop:* add the `openworks` block from the main README to `%APPDATA%\Claude\claude_desktop_config.json`, then restart Claude.
   - *ChatGPT desktop app:* open the `D:\openworks` folder in the app (it reads `.agents/plugins/marketplace.json`) and enable **openworks-workflow-kit**.
   - *ChatGPT on the web:* see [docs/REMOTE_SERVER_AND_LOGIN.md](../docs/REMOTE_SERVER_AND_LOGIN.md).
4. **Paste this prompt:**
   > Use the freight-audit skill on 08-freight-overcharge-audit/demo-data and tell me how much we can claim back.

   You should get a one-sentence answer, a table of numbers, and any items waiting for approval. Nothing is sent anywhere.

## Before you start (checklist)
- [ ] Owner is present and can sign in to their own accounts
- [ ] ChatGPT **Business** workspace (OpenWorks businesses get 3 months free) or Claude Pro/Team/Enterprise
- [ ] Python 3.10+ installed (only for the local server; not needed with a hosted server)
- [ ] Carrier invoice CSV exports (UPS/FedEx/USPS/LTL)
- [ ] Your contracted rate card (or published rates)
- [ ] `connections.example.json` copied to `%USERPROFILE%\openworks-data\connections.json`
- [ ] Before/after numbers written down (see [Measure the result](#measure-the-result-pilot))

## Step 1: Get your data in (pick ONE route per system)
The AI tries these in order: **official connector → live API → CSV export**. Use the first one that works for you.

### Shopify
**Route A: official connector (best, about 2 min)**
- ChatGPT: **Plugins** → **Shopify** → **Connect**. Claude: **Connectors → Shopify**. Then approve the access level in Shopify admin (read-only is enough).

**Route B: live API, read-only (about 10 min, for scheduled runs without a chat open)**
- `SHOPIFY_SHOP` + `SHOPIFY_ACCESS_TOKEN` in `.env` ([how](../00-connect-your-systems/OWNER_GUIDE.md#shopify)). Then: *"live_pull shopify order_lines from 2026-11-01 to 2026-11-30"* (also `inventory`).

**Route C: CSV export (always works, about 3 min)**
- Shopify admin → **Orders** → **Export** → *All orders*, CSV. Products: **Products → Export**.
- Save it to `%USERPROFILE%\openworks-data\exports\` and put the path in `connections.json`.

*Rule:* Read scopes only. Don't create tokens for AI tools outside the steps in the connection guide.

Using **Toast, Clover, Xero, Jobber, Mindbody** or something else? Export the same report from that system and use Route C.

## Step 2: Install the plugin
**ChatGPT (Business)**
1. An admin turns on developer mode: **Workspace settings → Permissions & roles → Developer mode / custom MCP**.
2. You: **Settings → Apps → Advanced settings → Developer mode ON**.
3. Desktop: open `D:\openworks` in the ChatGPT desktop app and enable **openworks-workflow-kit** when prompted. Web: **Plugins → + → Add custom MCP server** with your hosted URL ([login guide](../docs/REMOTE_SERVER_AND_LOGIN.md)).
4. Start a new chat, then **+** → turn on **openworks-workflow-kit**. Type *"use the freight-audit skill"* to confirm it loads.

**Claude**
1. Claude Code: `/plugin marketplace add D:\openworks` then `/plugin install openworks-workflow-kit@openworks`.
2. Claude Desktop: add the MCP block from the main README and upload `skills/freight-audit/SKILL.md` under **Settings → Capabilities → Skills**.
3. Remote: **Settings → Connectors → Add custom connector** with your hosted URL.

## Step 3: Put it on a schedule
**ChatGPT:** **Agents → New workspace agent**
- **Name:** Freight & Shipping Overcharge Audit
- **Schedule:** Weekly, Tuesday after invoices post
- **Tools:** openworks-workflow-kit + the connectors from Step 1
- **Approvals:** require approval for every send, post, payment or change
- **Instructions** (paste):
  ```
  You run the "Freight & Shipping Overcharge Audit" workflow for this business on schedule (Weekly, Tuesday after invoices post). Use the freight-audit skill and the OpenWorks tools for every number. Get data from Shopify using connections_status to pick the route. Produce: a one-sentence summary, a table of key numbers, and the items waiting for approval. Never send, post, pay or change anything yourself. Queue it for the owner's approval. If data is missing or thin, say exactly what's missing.
  ```

**Claude:** create a **scheduled task** with the same timing and paste the same instructions.

## Step 4: First run on your data
1. Run it by hand once: *"Run the Freight & Shipping Overcharge Audit for this week using my real data."*
2. Compare 2–3 numbers against something the owner already trusts (a bank statement, the POS report).
3. Fix any column or date-range mismatches (see [Input format](#input-format)).
4. Approve or reject the queued items together, so the owner sees how approvals work.

## Weekly routine
1. Load carrier invoice lines and the rate card.
2. Call `freight_audit` (include residential fee if contracted).
3. Show overcharges and duplicates; total the recoverable amount.
4. Draft the claim submission for approval.

Typical time: **10–20 minutes** of owner review per run.

## What never happens automatically
- Claims list approved before submission
- Messages, posts, payments and changes to your systems are only **queued**. The owner approves each one (`list_pending_approvals` → `decide_approval`), and every decision goes in the audit log.
- No passwords, API keys, card or bank numbers are ever typed into the chat.

## Prompts you can copy
- *"Run the Freight & Shipping Overcharge Audit for this week."*
- *"Show only what needs my approval."*
- *"Compare this week to last week and explain the biggest change in one sentence."*
- *"Which inputs are missing or look wrong?"*
- *"Start a pilot for this workflow with metrics "$ refunded per quarter", "% of invoices audited (target 100%)"."*

## Input format
These are the fields the tools expect. The demo file `demo-data/demo.json` has a full example. CSV exports are mapped to these fields automatically or by the AI.

| Field | What it is | Example (demo data) |
|---|---|---|
| `rate_card` | map of name → record (`2`, `5`) | `{"ground": {"2": [[5, 9.0], [10, 12.0], [20, 16.0]], "5": [[5, 11.0], [10, 15.0], [20, …` |
| `residential_fee` | number | `4.5` |
| `shipments` | list of records with fields: `tracking`, `service`, `zone`, `weight_lb`, `billed`, `residential` | `[{"tracking": "1Z001", "service": "ground", "zone": 2, "weight_lb": 4, "billed": 9.0, "…` |

## Your data
Shipment and billing data; customer addresses only as included in carrier files.

## Measure the result (pilot)
Write down the "before" numbers on day one and measure the same way afterward. Full method: [pilot/PILOT_PLAN.md](../pilot/PILOT_PLAN.md).

| Measure | Before | After | How measured (same both times) |
|---|---|---|---|
| $ refunded per quarter | | | |
| % of invoices audited (target 100%) | | | |

In chat: *"Start a pilot for [business] using workflow \"Freight & Shipping Overcharge Audit\" with metrics "$ refunded per quarter", "% of invoices audited (target 100%)"."* Then record "baseline" now and "after" later. *"Show the pilot report"* gives you a before/after table you can share once the owner signs [the consent form](../pilot/CONSENT_FORM.md).

## Troubleshooting
| Problem | Fix |
|---|---|
| The skill doesn't show up in ChatGPT | Make sure the plugin is installed and enabled for this chat (**+** → plugins), and that you're in a Business workspace. Start a new chat after installing. |
| "Missing environment variables …" | Live connector keys aren't set. Add them to `%USERPROFILE%\openworks-data\.env` and restart the server, or use CSV exports instead. |
| The AI does the math itself instead of calling the tools | Say: *"Use the OpenWorks tools for every number."* The skill already asks for this. Usually the server isn't connected; check with *"run connections_status"*. |
| Numbers look wrong | Check the export's date range and that columns match the input table above. Run the demo first to confirm the setup works. |
| Something was sent that shouldn't have been | Nothing in the kit sends anything. Check whether another app or automation did it. Approvals and their history are listed with *"list pending approvals"* and in the audit log. |
| ChatGPT says the server needs login | You're using the web/remote server. Follow [docs/REMOTE_SERVER_AND_LOGIN.md](../docs/REMOTE_SERVER_AND_LOGIN.md). |

## Limits
Accessorial charges vary by contract; add them to the rate card for full coverage.

## 60-minute workshop outline (teach the owner to run it alone)
1. 10 min: pull last month's invoice
2. 20 min: build the rate card Sheet
3. 20 min: run the audit
4. 10 min: file claims

## Tool reference
| Tool | What it does | Inputs |
|---|---|---|
| `freight_audit` | Find carrier overcharges and duplicate tracking numbers. | `shipments` (array), `rate_card` (object), `residential_fee` (number (optional)) |

Shared tools available in every workflow: `connections_status`, `live_status`, `live_pull`, `list_pending_approvals`, `decide_approval`, `pilot_start`, `pilot_measure`, `pilot_report`.
