# Collections & Cash Flow

**Get paid faster without awkward calls: ranked overdue list, polite reminders you approve, pay-now links.**

| | |
|---|---|
| **Who it's for** | Service firms, contractors, wholesalers and caterers who invoice customers on terms. |
| **Time to set up** | about 5 minutes with demo data · 15–30 minutes on your own data |
| **Runs on** | ChatGPT Business (plugin + Workspace Agent) or Claude (plugin / connector) |
| **Reads from** | QuickBooks Online, Stripe |
| **Schedule** | Weekdays 8am; on payment received (event) |
| **Main result** | Days sales outstanding (DSO); $ over 30 days late |

**Contents:** [Problem](#the-problem) · [Quick start](#5-minute-quick-start-demo-data) · [Checklist](#before-you-start-checklist) · [Data](#step-1-get-your-data-in-pick-one-route-per-system) · [Install](#step-2-install-the-plugin) · [Schedule](#step-3-put-it-on-a-schedule) · [First run](#step-4-first-run-on-your-data) · [Routine](#weekly-routine) · [Approvals](#what-never-happens-automatically) · [Prompts](#prompts-you-can-copy) · [Inputs](#input-format) · [Measure](#measure-the-result-pilot) · [Troubleshooting](#troubleshooting) · [Tools](#tool-reference)

## The problem
"I'm owed $18,000 and I hate chasing people. By the time I call, it's 60 days late."

## What you get
Every weekday: overdue invoices ranked by risk, the next reminder drafted for each (email -> text -> phone script), each with a pay-now link. You tap approve; payments close invoices and stop reminders automatically.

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
   pytest 03-collections-cash-flow -v
   ```
3. **Connect the server to your AI app** (pick one):
   - *Claude Desktop:* add the `openworks` block from the main README to `%APPDATA%\Claude\claude_desktop_config.json`, then restart Claude.
   - *ChatGPT desktop app:* open the `D:\openworks` folder in the app (it reads `.agents/plugins/marketplace.json`) and enable **openworks-workflow-kit**.
   - *ChatGPT on the web:* see [docs/REMOTE_SERVER_AND_LOGIN.md](../docs/REMOTE_SERVER_AND_LOGIN.md).
4. **Paste this prompt:**
   > Use the collections-cash-flow skill on the invoices in 03-collections-cash-flow/demo-data and queue today's reminders for my approval.

   You should get a one-sentence answer, a table of numbers, and any items waiting for approval. Nothing is sent anywhere.

## Before you start (checklist)
- [ ] Owner is present and can sign in to their own accounts
- [ ] ChatGPT **Business** workspace (OpenWorks businesses get 3 months free) or Claude Pro/Team/Enterprise
- [ ] Python 3.10+ installed (only for the local server; not needed with a hosted server)
- [ ] Open invoices (QuickBooks/Xero/Square/Stripe or a Sheet)
- [ ] Customer contact info and whether they agreed to texts
- [ ] Payment link provider (Stripe, Square or QuickBooks Payments)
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
4. Start a new chat, then **+** → turn on **openworks-workflow-kit**. Type *"use the collections-cash-flow skill"* to confirm it loads.

**Claude**
1. Claude Code: `/plugin marketplace add D:\openworks` then `/plugin install openworks-workflow-kit@openworks`.
2. Claude Desktop: add the MCP block from the main README and upload `skills/collections-cash-flow/SKILL.md` under **Settings → Capabilities → Skills**.
3. Remote: **Settings → Connectors → Add custom connector** with your hosted URL.

## Step 3: Put it on a schedule
**ChatGPT:** **Agents → New workspace agent**
- **Name:** Collections & Cash Flow
- **Schedule:** Weekdays 8am; on payment received (event)
- **Tools:** openworks-workflow-kit + the connectors from Step 1
- **Approvals:** require approval for every send, post, payment or change
- **Instructions** (paste):
  ```
  You run the "Collections & Cash Flow" workflow for this business on schedule (Weekdays 8am; on payment received (event)). Use the collections-cash-flow skill and the OpenWorks tools for every number. Get data from QuickBooks Online, Stripe using connections_status to pick the route. Produce: a one-sentence summary, a table of key numbers, and the items waiting for approval. Never send, post, pay or change anything yourself. Queue it for the owner's approval. If data is missing or thin, say exactly what's missing.
  ```

**Claude:** create a **scheduled task** with the same timing and paste the same instructions.

## Step 4: First run on your data
1. Run it by hand once: *"Run the Collections & Cash Flow for this week using my real data."*
2. Compare 2–3 numbers against something the owner already trusts (a bank statement, the POS report).
3. Fix any column or date-range mismatches (see [Input format](#input-format)).
4. Approve or reject the queued items together, so the owner sees how approvals work.

## Weekly routine
1. Load open invoices and each customer's payment history.
2. Call `collections_risk` per invoice; sort highest risk and largest $ first.
3. For each invoice that is due for a step, call `collections_queue_reminder` (pass sms_consent from the customer record).
4. Show the approval list with tone, channel and pay link. Never send anything yourself.
5. Report DSO by customer and anyone who should be on deposit-required terms.

Typical time: **10–20 minutes** of owner review per run.

## What never happens automatically
- Every reminder waits for owner approval
- Texts only go to customers with recorded SMS consent - otherwise email
- Payment plans and write-offs are always the owner's call
- Messages, posts, payments and changes to your systems are only **queued**. The owner approves each one (`list_pending_approvals` → `decide_approval`), and every decision goes in the audit log.
- No passwords, API keys, card or bank numbers are ever typed into the chat.

## Prompts you can copy
- *"Run the Collections & Cash Flow for this week."*
- *"Show only what needs my approval."*
- *"Compare this week to last week and explain the biggest change in one sentence."*
- *"Which inputs are missing or look wrong?"*
- *"Start a pilot for this workflow with metrics "Days sales outstanding (DSO); $ over 30 days late", "Owner minutes per week spent chasing"."*

## Input format
These are the fields the tools expect. The demo file `demo-data/demo.json` has a full example. CSV exports are mapped to these fields automatically or by the AI.

| Field | What it is | Example (demo data) |
|---|---|---|
| `invoices` | list of records with fields: `id`, `customer`, `amount`, `days_past_due`, `avg_days_late`, `late_ratio`, `sms_consent` | `[{"id": 101, "customer": "Smith Co", "amount": 1200, "days_past_due": 10, "avg_days_lat…` |
| `paid` | list of records with fields: `customer`, `issued`, `due`, `paid_on` | `[{"customer": "Smith Co", "issued": "2026-09-01", "due": "2026-10-01", "paid_on": "2026…` |

## Your data
Customer names, emails, phone numbers and invoice amounts. Store consent records. No card or bank numbers are handled - payment links come from the processor.

## Measure the result (pilot)
Write down the "before" numbers on day one and measure the same way afterward. Full method: [pilot/PILOT_PLAN.md](../pilot/PILOT_PLAN.md).

| Measure | Before | After | How measured (same both times) |
|---|---|---|---|
| Days sales outstanding (DSO); $ over 30 days late | | | |
| Owner minutes per week spent chasing | | | |

In chat: *"Start a pilot for [business] using workflow \"Collections & Cash Flow\" with metrics "Days sales outstanding (DSO); $ over 30 days late", "Owner minutes per week spent chasing"."* Then record "baseline" now and "after" later. *"Show the pilot report"* gives you a before/after table you can share once the owner signs [the consent form](../pilot/CONSENT_FORM.md).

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
Risk score starts generic; it gets sharper after ~3 months of payment history.

## 60-minute workshop outline (teach the owner to run it alone)
1. 10 min: aging report today
2. 15 min: write your reminder tone together
3. 20 min: queue + approve first batch
4. 10 min: turn on pay links
5. 5 min: pick DSO target

## Tool reference
| Tool | What it does | Inputs |
|---|---|---|
| `collections_risk` | Probability (0-1) that this invoice will be paid late. | `avg_days_late` (number), `late_ratio` (number), `invoice_amount` (number), `days_outstanding` (integer) |
| `collections_queue_reminder` | Draft the next reminder in the escalation sequence and QUEUE it for owner approval (not sent). | `invoice_id` (integer), `amount` (number), `customer` (string), `days_past_due` (integer), `risk` (number), `sms_consent` (boolean (optional)) |
| `list_pending_approvals` | Everything waiting for the owner's approval. | no inputs |
| `decide_approval` | Approve or reject a queued item. Only call this when the owner has explicitly said so. | `approval_id` (integer), `approve` (boolean), `reason` (string (optional)) |
| `collections_dso` | Days sales outstanding per customer. invoices: [{customer, issued, paid_on, due}]. | `invoices` (array) |

Shared tools available in every workflow: `connections_status`, `live_status`, `live_pull`, `list_pending_approvals`, `decide_approval`, `pilot_start`, `pilot_measure`, `pilot_report`.
