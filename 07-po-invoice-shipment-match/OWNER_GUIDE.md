# PO / Shipment / Invoice Match

**Catch vendor billing errors and chargebacks before you pay them.**

| | |
|---|---|
| **Who it's for** | Product makers selling to retailers, wholesalers, restaurants and manufacturers buying from many vendors. |
| **Time to set up** | about 5 minutes with demo data · 15–30 minutes on your own data |
| **Runs on** | ChatGPT Business (plugin + Workspace Agent) or Claude (plugin / connector) |
| **Reads from** | QuickBooks Online |
| **Schedule** | Daily 5pm, or on new invoice email |
| **Main result** | $ errors caught/recovered per month |

**Contents:** [Problem](#the-problem) · [Quick start](#5-minute-quick-start-demo-data) · [Checklist](#before-you-start-checklist) · [Data](#step-1-get-your-data-in-pick-one-route-per-system) · [Install](#step-2-install-the-plugin) · [Schedule](#step-3-put-it-on-a-schedule) · [First run](#step-4-first-run-on-your-data) · [Routine](#weekly-routine) · [Approvals](#what-never-happens-automatically) · [Prompts](#prompts-you-can-copy) · [Inputs](#input-format) · [Measure](#measure-the-result-pilot) · [Troubleshooting](#troubleshooting) · [Tools](#tool-reference)

## The problem
"We got hit with chargebacks and paid invoices for things that never shipped. Nobody has time to check every line."

## What you get
Every invoice checked against its purchase order and what actually arrived. A mismatch table with dollar impact and a ready-to-send dispute letter per vendor.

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
   pytest 07-po-invoice-shipment-match -v
   ```
3. **Connect the server to your AI app** (pick one):
   - *Claude Desktop:* add the `openworks` block from the main README to `%APPDATA%\Claude\claude_desktop_config.json`, then restart Claude.
   - *ChatGPT desktop app:* open the `D:\openworks` folder in the app (it reads `.agents/plugins/marketplace.json`) and enable **openworks-workflow-kit**.
   - *ChatGPT on the web:* see [docs/REMOTE_SERVER_AND_LOGIN.md](../docs/REMOTE_SERVER_AND_LOGIN.md).
4. **Paste this prompt:**
   > Use the po-invoice-match skill on 07-po-invoice-shipment-match/demo-data and draft any dispute letters.

   You should get a one-sentence answer, a table of numbers, and any items waiting for approval. Nothing is sent anywhere.

## Before you start (checklist)
- [ ] Owner is present and can sign in to their own accounts
- [ ] ChatGPT **Business** workspace (OpenWorks businesses get 3 months free) or Claude Pro/Team/Enterprise
- [ ] Python 3.10+ installed (only for the local server; not needed with a hosted server)
- [ ] Purchase orders (Sheet/QuickBooks/email)
- [ ] Receiving or shipping records (packing slips, ASNs, BOLs)
- [ ] Vendor invoices (email/PDF)
- [ ] `connections.example.json` copied to `%USERPROFILE%\openworks-data\connections.json`
- [ ] Before/after numbers written down (see [Measure the result](#measure-the-result-pilot))

## Step 1: Get your data in (pick ONE route per system)
The AI tries these in order: **official connector → live API → CSV export**. Use the first one that works for you.

### QuickBooks Online
**Route A: official connector (best, about 2 min)**
- ChatGPT: **Plugins** (left sidebar) → search **Intuit QuickBooks** → **Connect** → sign in to Intuit → pick the company → **Allow**. (U.S. QuickBooks Online only.)
- Claude: **Settings → Connectors** → **QuickBooks** → **Connect** → sign in → **Allow**.

**Route B: live API, read-only (about 10 min, for scheduled runs without a chat open)**
- `QBO_CLIENT_ID`, `QBO_CLIENT_SECRET`, `QBO_REFRESH_TOKEN`, `QBO_REALM_ID` in your `.env` (how to get them: [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md#quickbooks-online)). Then ask: *"live_pull quickbooks open_invoices"* (also `bills`, `deposits`, `transactions`).

**Route C: CSV export (always works, about 3 min)**
- QuickBooks → **Reports** → search the report (*A/R Aging Detail*, *Profit and Loss*, *Transaction Detail by Account*) → set the dates → **Export** (top-right icon) → **Export to CSV/Excel**.
- Save it to `%USERPROFILE%\openworks-data\exports\` and put the path in `connections.json`.

*Rule:* Draft-only. The AI never posts entries or sends invoices.

Using **Toast, Clover, Xero, Jobber, Mindbody** or something else? Export the same report from that system and use Route C.

## Step 2: Install the plugin
**ChatGPT (Business)**
1. An admin turns on developer mode: **Workspace settings → Permissions & roles → Developer mode / custom MCP**.
2. You: **Settings → Apps → Advanced settings → Developer mode ON**.
3. Desktop: open `D:\openworks` in the ChatGPT desktop app and enable **openworks-workflow-kit** when prompted. Web: **Plugins → + → Add custom MCP server** with your hosted URL ([login guide](../docs/REMOTE_SERVER_AND_LOGIN.md)).
4. Start a new chat, then **+** → turn on **openworks-workflow-kit**. Type *"use the po-invoice-match skill"* to confirm it loads.

**Claude**
1. Claude Code: `/plugin marketplace add D:\openworks` then `/plugin install openworks-workflow-kit@openworks`.
2. Claude Desktop: add the MCP block from the main README and upload `skills/po-invoice-match/SKILL.md` under **Settings → Capabilities → Skills**.
3. Remote: **Settings → Connectors → Add custom connector** with your hosted URL.

## Step 3: Put it on a schedule
**ChatGPT:** **Agents → New workspace agent**
- **Name:** PO / Shipment / Invoice Match
- **Schedule:** Daily 5pm, or on new invoice email
- **Tools:** openworks-workflow-kit + the connectors from Step 1
- **Approvals:** require approval for every send, post, payment or change
- **Instructions** (paste):
  ```
  You run the "PO / Shipment / Invoice Match" workflow for this business on schedule (Daily 5pm, or on new invoice email). Use the po-invoice-match skill and the OpenWorks tools for every number. Get data from QuickBooks Online using connections_status to pick the route. Produce: a one-sentence summary, a table of key numbers, and the items waiting for approval. Never send, post, pay or change anything yourself. Queue it for the owner's approval. If data is missing or thin, say exactly what's missing.
  ```

**Claude:** create a **scheduled task** with the same timing and paste the same instructions.

## Step 4: First run on your data
1. Run it by hand once: *"Run the PO / Shipment / Invoice Match for this week using my real data."*
2. Compare 2–3 numbers against something the owner already trusts (a bank statement, the POS report).
3. Fix any column or date-range mismatches (see [Input format](#input-format)).
4. Approve or reject the queued items together, so the owner sees how approvals work.

## Weekly routine
1. Extract PO, shipment and invoice lines (po, sku, qty, price).
2. Call `match_three_way`.
3. Group issues by vendor; total the impact.
4. Call `match_dispute_letter` per vendor and queue for approval.

Typical time: **10–20 minutes** of owner review per run.

## What never happens automatically
- Every dispute letter is approved before sending
- No invoice is paid or held automatically
- Messages, posts, payments and changes to your systems are only **queued**. The owner approves each one (`list_pending_approvals` → `decide_approval`), and every decision goes in the audit log.
- No passwords, API keys, card or bank numbers are ever typed into the chat.

## Prompts you can copy
- *"Run the PO / Shipment / Invoice Match for this week."*
- *"Show only what needs my approval."*
- *"Compare this week to last week and explain the biggest change in one sentence."*
- *"Which inputs are missing or look wrong?"*
- *"Start a pilot for this workflow with metrics "$ errors caught/recovered per month", "Hours per week reconciling"."*

## Input format
These are the fields the tools expect. The demo file `demo-data/demo.json` has a full example. CSV exports are mapped to these fields automatically or by the AI.

| Field | What it is | Example (demo data) |
|---|---|---|
| `pos` | list of records with fields: `po`, `sku`, `qty`, `price` | `[{"po": "PO-1", "sku": "MUG-01", "qty": 100, "price": 4.0}, {"po": "PO-1", "sku": "BOX-…` |
| `shipments` | list of records with fields: `po`, `sku`, `qty` | `[{"po": "PO-1", "sku": "MUG-01", "qty": 90}, {"po": "PO-1", "sku": "BOX-02", "qty": 50}]` |
| `invoices` | list of records with fields: `invoice`, `po`, `sku`, `qty`, `price` | `[{"invoice": "INV-77", "po": "PO-1", "sku": "MUG-01", "qty": 100, "price": 4.0}, {"invo…` |
| `vendor` | text | `"Acme Supply"` |

## Your data
Vendor pricing and order data. No personal data.

## Measure the result (pilot)
Write down the "before" numbers on day one and measure the same way afterward. Full method: [pilot/PILOT_PLAN.md](../pilot/PILOT_PLAN.md).

| Measure | Before | After | How measured (same both times) |
|---|---|---|---|
| $ errors caught/recovered per month | | | |
| Hours per week reconciling | | | |

In chat: *"Start a pilot for [business] using workflow \"PO / Shipment / Invoice Match\" with metrics "$ errors caught/recovered per month", "Hours per week reconciling"."* Then record "baseline" now and "after" later. *"Show the pilot report"* gives you a before/after table you can share once the owner signs [the consent form](../pilot/CONSENT_FORM.md).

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
Line items must share a PO number and SKU; messy SKUs need a mapping table first.

## 60-minute workshop outline (teach the owner to run it alone)
1. 10 min: find one past billing error
2. 20 min: set up PO/receiving/invoice exports
3. 20 min: run the match
4. 10 min: approve a dispute letter

## Tool reference
| Tool | What it does | Inputs |
|---|---|---|
| `match_three_way` | Compare invoices to purchase orders and receipts; return mismatches with $ impact. | `pos` (array), `shipments` (array), `invoices` (array) |
| `match_dispute_letter` | Draft a dispute letter for a vendor and QUEUE it for owner approval. | `vendor` (string), `issues` (array) |

Shared tools available in every workflow: `connections_status`, `live_status`, `live_pull`, `list_pending_approvals`, `decide_approval`, `pilot_start`, `pilot_measure`, `pilot_report`.
