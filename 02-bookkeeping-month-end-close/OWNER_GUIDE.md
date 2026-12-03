# Bookkeeping & Month-End Close

**Categorized books, flagged problems and an accountant-ready close packet every month.**

| | |
|---|---|
| **Who it's for** | Owner-run businesses that do their own books in QuickBooks/Xero or hand a shoebox to an accountant. |
| **Time to set up** | about 5 minutes with demo data · 15–30 minutes on your own data |
| **Runs on** | ChatGPT Business (plugin + Workspace Agent) or Claude (plugin / connector) |
| **Reads from** | QuickBooks Online |
| **Schedule** | Weekly categorization Monday 7am; month-end close on business day 3 |
| **Main result** | Hours to close the month; number of accountant follow-up questions |

**Contents:** [Problem](#the-problem) · [Quick start](#5-minute-quick-start-demo-data) · [Checklist](#before-you-start-checklist) · [Data](#step-1-get-your-data-in-pick-one-route-per-system) · [Install](#step-2-install-the-plugin) · [Schedule](#step-3-put-it-on-a-schedule) · [First run](#step-4-first-run-on-your-data) · [Routine](#weekly-routine) · [Approvals](#what-never-happens-automatically) · [Prompts](#prompts-you-can-copy) · [Inputs](#input-format) · [Measure](#measure-the-result-pilot) · [Troubleshooting](#troubleshooting) · [Tools](#tool-reference)

## The problem
"I spend two weekends a month in QuickBooks and still my accountant sends back questions."

## What you get
Weekly: transactions categorized with a confidence level; anything unsure goes to a short review list. Monthly: reconciliations, anomalies (duplicates, new subscriptions, price increases) and a one-page plain-English summary + close packet for the accountant.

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
   pytest 02-bookkeeping-month-end-close -v
   ```
3. **Connect the server to your AI app** (pick one):
   - *Claude Desktop:* add the `openworks` block from the main README to `%APPDATA%\Claude\claude_desktop_config.json`, then restart Claude.
   - *ChatGPT desktop app:* open the `D:\openworks` folder in the app (it reads `.agents/plugins/marketplace.json`) and enable **openworks-workflow-kit**.
   - *ChatGPT on the web:* see [docs/REMOTE_SERVER_AND_LOGIN.md](../docs/REMOTE_SERVER_AND_LOGIN.md).
4. **Paste this prompt:**
   > Use the bookkeeping-close skill on 02-bookkeeping-month-end-close/demo-data: categorize, list anomalies and write the monthly summary.

   You should get a one-sentence answer, a table of numbers, and any items waiting for approval. Nothing is sent anywhere.

## Before you start (checklist)
- [ ] Owner is present and can sign in to their own accounts
- [ ] ChatGPT **Business** workspace (OpenWorks businesses get 3 months free) or Claude Pro/Team/Enterprise
- [ ] Python 3.10+ installed (only for the local server; not needed with a hosted server)
- [ ] Bank/card transactions (QuickBooks or Xero connection, read-only to start; or CSV exports)
- [ ] Bank statement ending balances
- [ ] Receipts (photos or email) - optional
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
4. Start a new chat, then **+** → turn on **openworks-workflow-kit**. Type *"use the bookkeeping-close skill"* to confirm it loads.

**Claude**
1. Claude Code: `/plugin marketplace add D:\openworks` then `/plugin install openworks-workflow-kit@openworks`.
2. Claude Desktop: add the MCP block from the main README and upload `skills/bookkeeping-close/SKILL.md` under **Settings → Capabilities → Skills**.
3. Remote: **Settings → Connectors → Add custom connector** with your hosted URL.

## Step 3: Put it on a schedule
**ChatGPT:** **Agents → New workspace agent**
- **Name:** Bookkeeping & Month-End Close
- **Schedule:** Weekly categorization Monday 7am; month-end close on business day 3
- **Tools:** openworks-workflow-kit + the connectors from Step 1
- **Approvals:** require approval for every send, post, payment or change
- **Instructions** (paste):
  ```
  You run the "Bookkeeping & Month-End Close" workflow for this business on schedule (Weekly categorization Monday 7am; month-end close on business day 3). Use the bookkeeping-close skill and the OpenWorks tools for every number. Get data from QuickBooks Online using connections_status to pick the route. Produce: a one-sentence summary, a table of key numbers, and the items waiting for approval. Never send, post, pay or change anything yourself. Queue it for the owner's approval. If data is missing or thin, say exactly what's missing.
  ```

**Claude:** create a **scheduled task** with the same timing and paste the same instructions.

## Step 4: First run on your data
1. Run it by hand once: *"Run the Bookkeeping & Month-End Close for this week using my real data."*
2. Compare 2–3 numbers against something the owner already trusts (a bank statement, the POS report).
3. Fix any column or date-range mismatches (see [Input format](#input-format)).
4. Approve or reject the queued items together, so the owner sees how approvals work.

## Weekly routine
1. Pull last period's transactions (read-only).
2. Call `books_categorize` for each; collect anything with needs_review=true into a review list.
3. Call `books_anomalies` and list duplicates, new subscriptions, price increases and unusually large bills.
4. Reconcile each account to the statement balance; list unmatched items.
5. Call `books_close_packet` and `books_monthly_summary`. Present: summary sentence, open items, review list.
6. Ask the owner to approve categories before anything is written back.

Typical time: **10–20 minutes** of owner review per run.

## What never happens automatically
- Nothing is posted to the ledger without owner approval
- Low-confidence categories (< 0.75) always go to review
- The tax figure is a planning worksheet for the CPA, never filed or paid by AI
- Messages, posts, payments and changes to your systems are only **queued**. The owner approves each one (`list_pending_approvals` → `decide_approval`), and every decision goes in the audit log.
- No passwords, API keys, card or bank numbers are ever typed into the chat.

## Prompts you can copy
- *"Run the Bookkeeping & Month-End Close for this week."*
- *"Show only what needs my approval."*
- *"Compare this week to last week and explain the biggest change in one sentence."*
- *"Which inputs are missing or look wrong?"*
- *"Start a pilot for this workflow with metrics "Hours to close the month; number of accountant follow-up questions", "% transactions auto-categorized correctly (eval)"."*

## Input format
These are the fields the tools expect. The demo file `demo-data/demo.json` has a full example. CSV exports are mapped to these fields automatically or by the AI.

| Field | What it is | Example (demo data) |
|---|---|---|
| `transactions` | list of records with fields: `date`, `vendor`, `description`, `amount` | `[{"date": "2026-11-02", "vendor": "Tractor Supply", "description": "FEED STORE #22", "a…` |
| `labeled` | list of records with fields: `vendor`, `description`, `category` | `[{"vendor": "Tractor Supply", "description": "FEED STORE #22", "category": "Supplies - …` |
| `this_month` | map of name → value | `{"revenue": 8000, "expenses": {"Feed": 2410, "Fuel": 600}}` |
| `last_month` | map of name → value | `{"revenue": 8100, "expenses": {"Feed": 2000, "Fuel": 600}}` |

## Your data
Financial data. Start read-only. No bank credentials are entered into ChatGPT/Claude - use the accounting app's own connector. Keep the packet in the owner's Drive.

## Measure the result (pilot)
Write down the "before" numbers on day one and measure the same way afterward. Full method: [pilot/PILOT_PLAN.md](../pilot/PILOT_PLAN.md).

| Measure | Before | After | How measured (same both times) |
|---|---|---|---|
| Hours to close the month; number of accountant follow-up questions | | | |
| % transactions auto-categorized correctly (eval) | | | |

In chat: *"Start a pilot for [business] using workflow \"Bookkeeping & Month-End Close\" with metrics "Hours to close the month; number of accountant follow-up questions", "% transactions auto-categorized correctly (eval)"."* Then record "baseline" now and "after" later. *"Show the pilot report"* gives you a before/after table you can share once the owner signs [the consent form](../pilot/CONSENT_FORM.md).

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
Categorization accuracy depends on history - expect more review items in month one. Tax estimate is simplified.

## 60-minute workshop outline (teach the owner to run it alone)
1. 10 min: how long close takes today (baseline)
2. 15 min: connect QuickBooks read-only
3. 20 min: categorize last month + review queue
4. 10 min: read the anomaly list together
5. 5 min: schedule it

## Tool reference
| Tool | What it does | Inputs |
|---|---|---|
| `books_categorize` | Categorize a bank transaction; low-confidence results are marked for review. | `description` (string), `vendor` (string (optional)) |
| `books_anomalies` | Flag duplicates, new subscriptions, price increases and unusually large bills. | `transactions` (array) |
| `books_close_packet` | Assemble the month-end close packet for the accountant. | `month` (string), `reconciliations` (array), `transactions` (array), `review_queue` (array), `summary` (string) |
| `books_cash_forecast` | Project weekly cash balances (e.g. 13 weeks) and flag shortfalls. | `start_cash` (number), `weekly_in` (array), `weekly_out` (array) |
| `books_monthly_summary` | Plain-English profit summary. Each month: {revenue, expenses: {category: amount}}. | `this_month` (object), `last_month` (object) |
| `books_cpa_worksheet` | Planning estimate of the quarterly tax payment, labeled for the owner's CPA (not tax advice). | `net_profit_ytd` (number), `quarters_elapsed` (integer) |

Shared tools available in every workflow: `connections_status`, `live_status`, `live_pull`, `list_pending_approvals`, `decide_approval`, `pilot_start`, `pilot_measure`, `pilot_report`.
