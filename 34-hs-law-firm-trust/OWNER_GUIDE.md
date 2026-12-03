# Small Law Firm Trust & Deadlines (Hot Springs)

**Monthly IOLTA three-way reconciliation, a deadline calendar and a first-pass conflict check.**

> **Built for Hot Springs, AR.** It uses the shared Hot Springs demand calendar (`hs_demand_calendar`): Oaklawn race days and stakes for the 2026–27 meet (Arkansas Derby: April 10, 2027), lake season (Memorial Day–Labor Day), the Jan–Feb lull, holidays, and your own `local-events.csv`.

| | |
|---|---|
| **Who it's for** | Small law firms. |
| **Time to set up** | about 5 minutes with demo data · 15–30 minutes on your own data |
| **Runs on** | ChatGPT Business (plugin + Workspace Agent) or Claude (plugin / connector) |
| **Reads from** | QuickBooks Online, Stripe |
| **Schedule** | Monthly by the 10th; on new matter |
| **Main result** | Reconciliation done by the 10th |

**Contents:** [Problem](#the-problem) · [Quick start](#5-minute-quick-start-demo-data) · [Checklist](#before-you-start-checklist) · [Data](#step-1-get-your-data-in-pick-one-route-per-system) · [Install](#step-2-install-the-plugin) · [Schedule](#step-3-put-it-on-a-schedule) · [First run](#step-4-first-run-on-your-data) · [Routine](#weekly-routine) · [Approvals](#what-never-happens-automatically) · [Prompts](#prompts-you-can-copy) · [Inputs](#input-format) · [Measure](#measure-the-result-pilot) · [Troubleshooting](#troubleshooting) · [Tools](#tool-reference)

## The problem
"Trust reconciliation is the thing I dread every month."

## What you get
Three-way reconciliation (bank, trust ledger, client ledgers) with negative-balance flags, deadline dates from a trigger date, and exact-name conflict hits.

## How this goes beyond today's tools
**What's out there now:** Practice-management suites (Clio) offer trust accounting at a monthly cost.

**What this adds:** Gives a QuickBooks-based small firm the three-way reconciliation and deadline math in minutes, with the attorney signing off.

## Compliance notes
Arkansas Rules of Professional Conduct (confidentiality, trust accounts). These are pointers, not legal advice.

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
   pytest 34-hs-law-firm-trust -v
   ```
3. **Connect the server to your AI app** (pick one):
   - *Claude Desktop:* add the `openworks` block from the main README to `%APPDATA%\Claude\claude_desktop_config.json`, then restart Claude.
   - *ChatGPT desktop app:* open the `D:\openworks` folder in the app (it reads `.agents/plugins/marketplace.json`) and enable **openworks-workflow-kit**.
   - *ChatGPT on the web:* see [docs/REMOTE_SERVER_AND_LOGIN.md](../docs/REMOTE_SERVER_AND_LOGIN.md).
4. **Paste this prompt:**
   > Use the hs-law-firm-trust skill on 34-hs-law-firm-trust/demo-data.

   You should get a one-sentence answer, a table of numbers, and any items waiting for approval. Nothing is sent anywhere.

## Before you start (checklist)
- [ ] Owner is present and can sign in to their own accounts
- [ ] ChatGPT **Business** workspace (OpenWorks businesses get 3 months free) or Claude Pro/Team/Enterprise
- [ ] Python 3.10+ installed (only for the local server; not needed with a hosted server)
- [ ] Bank balance
- [ ] Trust ledger balance
- [ ] Client ledger balances
- [ ] Trigger dates and rules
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

### Stripe
**Route A: official connector (best, about 2 min)**
- If your ChatGPT/Claude workspace lists a **Stripe** connector, connect it with read access.

**Route B: live API, read-only (about 10 min, for scheduled runs without a chat open)**
- `STRIPE_API_KEY` = a **restricted, read-only** key in `.env` ([how](../00-connect-your-systems/OWNER_GUIDE.md#stripe)). Then: *"live_pull stripe open_invoices"* (also `payouts`, `fees`).

**Route C: CSV export (always works, about 3 min)**
- Stripe Dashboard → **Invoices** (or **Balance → Payouts**) → filter → **Export** → CSV.
- Save it to `%USERPROFILE%\openworks-data\exports\` and put the path in `connections.json`.

*Rule:* Restricted read-only key. Refunds and charges are never made by the AI.

Using **Toast, Clover, Xero, Jobber, Mindbody** or something else? Export the same report from that system and use Route C.

## Step 2: Install the plugin
**ChatGPT (Business)**
1. An admin turns on developer mode: **Workspace settings → Permissions & roles → Developer mode / custom MCP**.
2. You: **Settings → Apps → Advanced settings → Developer mode ON**.
3. Desktop: open `D:\openworks` in the ChatGPT desktop app and enable **openworks-workflow-kit** when prompted. Web: **Plugins → + → Add custom MCP server** with your hosted URL ([login guide](../docs/REMOTE_SERVER_AND_LOGIN.md)).
4. Start a new chat, then **+** → turn on **openworks-workflow-kit**. Type *"use the hs-law-firm-trust skill"* to confirm it loads.

**Claude**
1. Claude Code: `/plugin marketplace add D:\openworks` then `/plugin install openworks-workflow-kit@openworks`.
2. Claude Desktop: add the MCP block from the main README and upload `skills/hs-law-firm-trust/SKILL.md` under **Settings → Capabilities → Skills**.
3. Remote: **Settings → Connectors → Add custom connector** with your hosted URL.

## Step 3: Put it on a schedule
**ChatGPT:** **Agents → New workspace agent**
- **Name:** Small Law Firm Trust & Deadlines (Hot Springs)
- **Schedule:** Monthly by the 10th; on new matter
- **Tools:** openworks-workflow-kit + the connectors from Step 1
- **Approvals:** require approval for every send, post, payment or change
- **Instructions** (paste):
  ```
  You run the "Small Law Firm Trust & Deadlines (Hot Springs)" workflow for this business on schedule (Monthly by the 10th; on new matter). Use the hs-law-firm-trust skill and the OpenWorks tools for every number. Get data from QuickBooks Online, Stripe using connections_status to pick the route. Produce: a one-sentence summary, a table of key numbers, and the items waiting for approval. Never send, post, pay or change anything yourself. Queue it for the owner's approval. If data is missing or thin, say exactly what's missing.
  ```

**Claude:** create a **scheduled task** with the same timing and paste the same instructions.

## Step 4: First run on your data
1. Run it by hand once: *"Run the Small Law Firm Trust & Deadlines (Hot Springs) for this week using my real data."*
2. Compare 2–3 numbers against something the owner already trusts (a bank statement, the POS report).
3. Fix any column or date-range mismatches (see [Input format](#input-format)).
4. Approve or reject the queued items together, so the owner sees how approvals work.

## Weekly routine
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_law_trust_reconcile` monthly.
3. On new matters: `hs_law_conflicts` and `hs_law_deadlines`.

Typical time: **10–20 minutes** of owner review per run.

## What never happens automatically
- Attorney reviews every reconciliation and deadline
- No trust money moved by AI
- Messages, posts, payments and changes to your systems are only **queued**. The owner approves each one (`list_pending_approvals` → `decide_approval`), and every decision goes in the audit log.
- No passwords, API keys, card or bank numbers are ever typed into the chat.

## Prompts you can copy
- *"Run the Small Law Firm Trust & Deadlines (Hot Springs) for this week."*
- *"Show only what needs my approval."*
- *"Compare this week to last week and explain the biggest change in one sentence."*
- *"Which inputs are missing or look wrong?"*
- *"Start a pilot for this workflow with metrics "Reconciliation done by the 10th", "Intake-to-engagement days"."*

## Input format
These are the fields the tools expect. The demo file `demo-data/demo.json` has a full example. CSV exports are mapped to these fields automatically or by the AI.

| Field | What it is | Example (demo data) |
|---|---|---|
| `bank_balance` | number | `84210.55` |
| `trust_ledger_balance` | number | `84210.55` |
| `client_ledgers` | map of name → value | `{"Smith": 40000.0, "Lane": 44310.55, "Ortiz": -100.0}` |
| `trigger_date` | text | `"2026-12-04"` |
| `rules` | map of name → record (`days`, `business`) | `{"answer due": {"days": 30, "business": false}, "response to motion": {"days": 14, "bus…` |
| `holidays` | list | `["2026-12-24", "2026-12-25"]` |
| `new_parties` | list | `["Lane, Robert", "Acme LLC"]` |
| `existing_parties` | list | `["Robert Lane", "Lane Robert", "Ozark Bank"]` |

## Your data
Client names only as needed; no privileged details without a firm data policy.

## Measure the result (pilot)
Write down the "before" numbers on day one and measure the same way afterward. Full method: [pilot/PILOT_PLAN.md](../pilot/PILOT_PLAN.md).

| Measure | Before | After | How measured (same both times) |
|---|---|---|---|
| Reconciliation done by the 10th | | | |
| Intake-to-engagement days | | | |

In chat: *"Start a pilot for [business] using workflow \"Small Law Firm Trust & Deadlines (Hot Springs)\" with metrics "Reconciliation done by the 10th", "Intake-to-engagement days"."* Then record "baseline" now and "after" later. *"Show the pilot report"* gives you a before/after table you can share once the owner signs [the consent form](../pilot/CONSENT_FORM.md).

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
Deadline rules must be verified against the applicable court rules.

## 60-minute workshop outline (teach the owner to run it alone)
1. 10 min: what this costs you today (baseline number)
2. 15 min: connect QuickBooks/Square/Shopify or drop in exports
3. 20 min: run it live on your own data
4. 10 min: set the schedule and approval rules
5. 5 min: pick the number we compare in 4 weeks

## Tool reference
| Tool | What it does | Inputs |
|---|---|---|
| `hs_demand_calendar` | Hot Springs daily demand index (1.0 = ordinary day) with drivers: Oaklawn race days & stakes, | `start` (string), `days` (integer (optional)), `events_csv` (string/null (optional)) |
| `hs_law_trust_reconcile` | IOLTA three-way reconciliation (attorney reviews and signs). | `bank_balance` (number), `trust_ledger_balance` (number), `client_ledgers` (object) |
| `hs_law_deadlines` | Deadline calendar from a trigger date. rules: {name: {days, business}} - verify against court rules. | `trigger_date` (string), `rules` (object), `holidays` (array/null (optional)) |
| `hs_law_conflicts` | Exact-name conflict hits (attorney still runs the full conflict check). | `new_parties` (array), `existing_parties` (array) |

Shared tools available in every workflow: `connections_status`, `live_status`, `live_pull`, `list_pending_approvals`, `decide_approval`, `pilot_start`, `pilot_measure`, `pilot_report`.
