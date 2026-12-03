# Gym Owner & Personal Trainer Operations (Hot Springs)

**Renew packages before they run out, pay trainers right, keep clients showing up and progressing.**

> **Built for Hot Springs, AR.** It uses the shared Hot Springs demand calendar (`hs_demand_calendar`): Oaklawn race days and stakes for the 2026–27 meet (Arkansas Derby: April 10, 2027), lake season (Memorial Day–Labor Day), the Jan–Feb lull, holidays, and your own `local-events.csv`.

| | |
|---|---|
| **Who it's for** | Gym owners with on-staff or independent trainers, and solo personal trainers (in-gym, studio or mobile). |
| **Time to set up** | about 5 minutes with demo data · 15–30 minutes on your own data |
| **Runs on** | ChatGPT Business (plugin + Workspace Agent) or Claude (plugin / connector) |
| **Reads from** | Square, QuickBooks Online, Stripe |
| **Schedule** | Weekly, Sunday 6pm (payroll + renewals); Monday client review |
| **Main result** | Package renewal rate |

**Contents:** [Problem](#the-problem) · [Quick start](#5-minute-quick-start-demo-data) · [Checklist](#before-you-start-checklist) · [Data](#step-1-get-your-data-in-pick-one-route-per-system) · [Install](#step-2-install-the-plugin) · [Schedule](#step-3-put-it-on-a-schedule) · [First run](#step-4-first-run-on-your-data) · [Routine](#weekly-routine) · [Approvals](#what-never-happens-automatically) · [Prompts](#prompts-you-can-copy) · [Inputs](#input-format) · [Measure](#measure-the-result-pilot) · [Troubleshooting](#troubleshooting) · [Tools](#tool-reference)

## The problem
"Clients run out of sessions and just drift away, I spend Sunday night doing trainer payroll by hand, and I can't tell which ads turn into members."

## What you get
Weekly: renewal list (sessions running low or about to expire), trainer pay and utilization, clients whose attendance is slipping, next-session load suggestions from workout logs, and which lead sources actually become members.

## How this goes beyond today's tools
**What's out there now:** Trainer apps (Trainerize, TrueCoach, PT Distinction) handle programming and messaging; gym software (Mindbody, Glofox, Square) handles bookings and payments. They rarely talk to each other.

**What this adds:** Joins the money side (packages, payouts, prepaid-session liability in QuickBooks) with the coaching side (attendance, double-progression suggestions) and the sales side (lead -> trial -> member by source) in one weekly review, with a hard stop on progression when a client reports pain.

## Compliance notes
Not medical advice; independent-contractor vs employee rules for trainers (check with your CPA); TCPA consent for texts. These are pointers, not legal advice.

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
   pytest 37-hs-gym-trainer-ops -v
   ```
3. **Connect the server to your AI app** (pick one):
   - *Claude Desktop:* add the `openworks` block from the main README to `%APPDATA%\Claude\claude_desktop_config.json`, then restart Claude.
   - *ChatGPT desktop app:* open the `D:\openworks` folder in the app (it reads `.agents/plugins/marketplace.json`) and enable **openworks-workflow-kit**.
   - *ChatGPT on the web:* see [docs/REMOTE_SERVER_AND_LOGIN.md](../docs/REMOTE_SERVER_AND_LOGIN.md).
4. **Paste this prompt:**
   > Use the hs-gym-trainer-ops skill on 37-hs-gym-trainer-ops/demo-data and give me this week's review.

   You should get a one-sentence answer, a table of numbers, and any items waiting for approval. Nothing is sent anywhere.

## Before you start (checklist)
- [ ] Owner is present and can sign in to their own accounts
- [ ] ChatGPT **Business** workspace (OpenWorks businesses get 3 months free) or Claude Pro/Team/Enterprise
- [ ] Python 3.10+ installed (only for the local server; not needed with a hosted server)
- [ ] Package sales (Square/Mindbody export): client, trainer, sessions bought/used, expiry, price
- [ ] Completed sessions by trainer
- [ ] Trainer pay terms (per session or % split) and available hours
- [ ] Attendance last 4 weeks per client
- [ ] Workout log for main lifts (optional)
- [ ] Leads with source and trial outcome
- [ ] `connections.example.json` copied to `%USERPROFILE%\openworks-data\connections.json`
- [ ] Before/after numbers written down (see [Measure the result](#measure-the-result-pilot))

## Step 1: Get your data in (pick ONE route per system)
The AI tries these in order: **official connector → live API → CSV export**. Use the first one that works for you.

### Square
**Route A: official connector (best, about 2 min)**
- ChatGPT/Claude: add a custom connector with URL `https://mcp.squareup.com/mcp` → **Sign in with Square** → approve **read** access only.

**Route B: live API, read-only (about 10 min, for scheduled runs without a chat open)**
- `SQUARE_ACCESS_TOKEN` in `.env` ([how](../00-connect-your-systems/OWNER_GUIDE.md#square)). Then: *"live_pull square daily_sales from 2026-11-01 to 2026-11-30"* (also `payouts`, `item_sales`, `locations`).

**Route C: CSV export (always works, about 3 min)**
- Square Dashboard → **Transactions** → set dates → **Export** → **Transactions CSV**. Item sales: **Reports → Item sales → Export**. Deposits: **Balance → Transfers → Export**.
- Save it to `%USERPROFILE%\openworks-data\exports\` and put the path in `connections.json`.

*Rule:* Read scopes only. Nothing changes in Square without approval.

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
4. Start a new chat, then **+** → turn on **openworks-workflow-kit**. Type *"use the hs-gym-trainer-ops skill"* to confirm it loads.

**Claude**
1. Claude Code: `/plugin marketplace add D:\openworks` then `/plugin install openworks-workflow-kit@openworks`.
2. Claude Desktop: add the MCP block from the main README and upload `skills/hs-gym-trainer-ops/SKILL.md` under **Settings → Capabilities → Skills**.
3. Remote: **Settings → Connectors → Add custom connector** with your hosted URL.

## Step 3: Put it on a schedule
**ChatGPT:** **Agents → New workspace agent**
- **Name:** Gym Owner & Personal Trainer Operations (Hot Springs)
- **Schedule:** Weekly, Sunday 6pm (payroll + renewals); Monday client review
- **Tools:** openworks-workflow-kit + the connectors from Step 1
- **Approvals:** require approval for every send, post, payment or change
- **Instructions** (paste):
  ```
  You run the "Gym Owner & Personal Trainer Operations (Hot Springs)" workflow for this business on schedule (Weekly, Sunday 6pm (payroll + renewals); Monday client review). Use the hs-gym-trainer-ops skill and the OpenWorks tools for every number. Get data from Square, QuickBooks Online, Stripe using connections_status to pick the route. Produce: a one-sentence summary, a table of key numbers, and the items waiting for approval. Never send, post, pay or change anything yourself. Queue it for the owner's approval. If data is missing or thin, say exactly what's missing.
  ```

**Claude:** create a **scheduled task** with the same timing and paste the same instructions.

## Step 4: First run on your data
1. Run it by hand once: *"Run the Gym Owner & Personal Trainer Operations (Hot Springs) for this week using my real data."*
2. Compare 2–3 numbers against something the owner already trusts (a bank statement, the POS report).
3. Fix any column or date-range mismatches (see [Input format](#input-format)).
4. Approve or reject the queued items together, so the owner sees how approvals work.

## Weekly routine
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_trainer_packages`; list renewals and expiring sessions first, plus the prepaid-session liability.
3. Call `hs_trainer_payouts` for the pay period; show pay, gym share and utilization per trainer.
4. Call `hs_trainer_clients`; draft check-ins for slipping clients (only those who opted in to texts) and show load suggestions for each trainer to accept or change.
5. For membership churn across the whole gym, also run `hs_fitness_churn`.

Typical time: **10–20 minutes** of owner review per run.

## What never happens automatically
- Trainer payroll is approved by the owner before it's paid
- Load/program changes are the trainer's call
- Any pain or injury report stops progression and is referred to a doctor/PT
- Client messages only with consent
- Messages, posts, payments and changes to your systems are only **queued**. The owner approves each one (`list_pending_approvals` → `decide_approval`), and every decision goes in the audit log.
- No passwords, API keys, card or bank numbers are ever typed into the chat.

## Prompts you can copy
- *"Run the Gym Owner & Personal Trainer Operations (Hot Springs) for this week."*
- *"Show only what needs my approval."*
- *"Compare this week to last week and explain the biggest change in one sentence."*
- *"Which inputs are missing or look wrong?"*
- *"Start a pilot for this workflow with metrics "Package renewal rate", "Trainer utilization % and lead-to-member %"."*

## Input format
These are the fields the tools expect. The demo file `demo-data/demo.json` has a full example. CSV exports are mapped to these fields automatically or by the AI.

| Field | What it is | Example (demo data) |
|---|---|---|
| `today` | text | `"2026-12-03"` |
| `packages` | list of records with fields: `client`, `trainer`, `sessions_bought`, `sessions_used`, `expires`, `price` | `[{"client": "Ana", "trainer": "Cole", "sessions_bought": 12, "sessions_used": 11, "expi…` |
| `sessions` | list of records with fields: `trainer`, `client`, `hours`, `price` | `[{"trainer": "Cole", "client": "Ana", "hours": 1, "price": 60}, {"trainer": "Cole", "cl…` |
| `comp` | map of name → record (`type`, `rate`) | `{"Cole": {"type": "per_session", "rate": 30}, "Dani": {"type": "split", "rate": 0.6}}` |
| `available_hours` | map of name → value | `{"Cole": 20, "Dani": 10}` |
| `clients` | list of records with fields: `client`, `scheduled_4w`, `attended_4w` | `[{"client": "Ana", "scheduled_4w": 8, "attended_4w": 8}, {"client": "Bo", "scheduled_4w…` |
| `log` | list of records with fields: `client`, `exercise`, `weight`, `target_reps`, `reps` | `[{"client": "Ana", "exercise": "Goblet squat", "weight": 40, "target_reps": [8, 12], "r…` |
| `leads` | list of records with fields: `source`, `booked_trial`, `showed`, `joined` | `[{"source": "Instagram", "booked_trial": true, "showed": true, "joined": false}, {"sour…` |

## Your data
Client names, attendance and workout numbers stay in your booking/training apps. No medical or health-condition details.

## Measure the result (pilot)
Write down the "before" numbers on day one and measure the same way afterward. Full method: [pilot/PILOT_PLAN.md](../pilot/PILOT_PLAN.md).

| Measure | Before | After | How measured (same both times) |
|---|---|---|---|
| Package renewal rate | | | |
| Trainer utilization % and lead-to-member % | | | |

In chat: *"Start a pilot for [business] using workflow \"Gym Owner & Personal Trainer Operations (Hot Springs)\" with metrics "Package renewal rate", "Trainer utilization % and lead-to-member %"."* Then record "baseline" now and "after" later. *"Show the pilot report"* gives you a before/after table you can share once the owner signs [the consent form](../pilot/CONSENT_FORM.md).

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
Progression suggestions use simple double-progression rules; they don't replace a trainer's judgment.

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
| `hs_trainer_packages` | Client packages: who to renew, sessions about to expire, and prepaid-session liability. | `packages` (array), `today` (string) |
| `hs_trainer_payouts` | Trainer pay (per-session or % split), gym share and utilization. | `sessions` (array), `comp` (object), `available_hours` (object) |
| `hs_trainer_clients` | Client attendance check-ins, next-session load suggestions (trainer approves; pain stops progression) | `clients` (array), `log` (array), `leads` (array/null (optional)) |
| `hs_fitness_churn` | At-risk members (with whether a text is allowed) and class-fill actions. | `members` (array), `contacts` (array), `hour` (integer), `classes` (array/null (optional)) |

Shared tools available in every workflow: `connections_status`, `live_status`, `live_pull`, `list_pending_approvals`, `decide_approval`, `pilot_start`, `pilot_measure`, `pilot_report`.
