# Salon & Barber Chair Utilization (Hot Springs)

**Fill empty chairs with clients who are overdue - only the ones who said yes to texts.**

> **Built for Hot Springs, AR.** It uses the shared Hot Springs demand calendar (`hs_demand_calendar`): Oaklawn race days and stakes for the 2026–27 meet (Arkansas Derby: April 10, 2027), lake season (Memorial Day–Labor Day), the Jan–Feb lull, holidays, and your own `local-events.csv`.

| | |
|---|---|
| **Who it's for** | Salons and barbershops, including booth-rent and solo stylists. |
| **Time to set up** | about 5 minutes with demo data · 15–30 minutes on your own data |
| **Runs on** | ChatGPT Business (plugin + Workspace Agent) or Claude (plugin / connector) |
| **Reads from** | Square |
| **Schedule** | Weekly, Monday; daily fill-in check |
| **Main result** | Chair utilization % |

**Contents:** [Problem](#the-problem) · [Quick start](#5-minute-quick-start-demo-data) · [Checklist](#before-you-start-checklist) · [Data](#step-1-get-your-data-in-pick-one-route-per-system) · [Install](#step-2-install-the-plugin) · [Schedule](#step-3-put-it-on-a-schedule) · [First run](#step-4-first-run-on-your-data) · [Routine](#weekly-routine) · [Approvals](#what-never-happens-automatically) · [Prompts](#prompts-you-can-copy) · [Inputs](#input-format) · [Measure](#measure-the-result-pilot) · [Troubleshooting](#troubleshooting) · [Tools](#tool-reference)

## The problem
"Thursday afternoons are dead and I've got 200 clients who haven't been back in 3 months."

## What you get
Median rebook interval, overdue clients, empty chair hours by stylist, and who can legally get a fill-in text right now.

## How this goes beyond today's tools
**What's out there now:** Booking apps send reminders and some offer AI receptionists.

**What this adds:** Predicts empty chair time per stylist and matches it to overdue clients with SMS consent inside quiet hours, plus a commission/booth-rent check against payouts.

## Compliance notes
TCPA prior express written consent for marketing texts. These are pointers, not legal advice.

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
   pytest 25-hs-salon-chair-utilization -v
   ```
3. **Connect the server to your AI app** (pick one):
   - *Claude Desktop:* add the `openworks` block from the main README to `%APPDATA%\Claude\claude_desktop_config.json`, then restart Claude.
   - *ChatGPT desktop app:* open the `D:\openworks` folder in the app (it reads `.agents/plugins/marketplace.json`) and enable **openworks-workflow-kit**.
   - *ChatGPT on the web:* see [docs/REMOTE_SERVER_AND_LOGIN.md](../docs/REMOTE_SERVER_AND_LOGIN.md).
4. **Paste this prompt:**
   > Use the hs-salon-chair-utilization skill on 25-hs-salon-chair-utilization/demo-data.

   You should get a one-sentence answer, a table of numbers, and any items waiting for approval. Nothing is sent anywhere.

## Before you start (checklist)
- [ ] Owner is present and can sign in to their own accounts
- [ ] ChatGPT **Business** workspace (OpenWorks businesses get 3 months free) or Claude Pro/Team/Enterprise
- [ ] Python 3.10+ installed (only for the local server; not needed with a hosted server)
- [ ] Visit history (Square Appointments)
- [ ] Stylist capacity and booked hours
- [ ] SMS consent list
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

Using **Toast, Clover, Xero, Jobber, Mindbody** or something else? Export the same report from that system and use Route C.

## Step 2: Install the plugin
**ChatGPT (Business)**
1. An admin turns on developer mode: **Workspace settings → Permissions & roles → Developer mode / custom MCP**.
2. You: **Settings → Apps → Advanced settings → Developer mode ON**.
3. Desktop: open `D:\openworks` in the ChatGPT desktop app and enable **openworks-workflow-kit** when prompted. Web: **Plugins → + → Add custom MCP server** with your hosted URL ([login guide](../docs/REMOTE_SERVER_AND_LOGIN.md)).
4. Start a new chat, then **+** → turn on **openworks-workflow-kit**. Type *"use the hs-salon-chair-utilization skill"* to confirm it loads.

**Claude**
1. Claude Code: `/plugin marketplace add D:\openworks` then `/plugin install openworks-workflow-kit@openworks`.
2. Claude Desktop: add the MCP block from the main README and upload `skills/hs-salon-chair-utilization/SKILL.md` under **Settings → Capabilities → Skills**.
3. Remote: **Settings → Connectors → Add custom connector** with your hosted URL.

## Step 3: Put it on a schedule
**ChatGPT:** **Agents → New workspace agent**
- **Name:** Salon & Barber Chair Utilization (Hot Springs)
- **Schedule:** Weekly, Monday; daily fill-in check
- **Tools:** openworks-workflow-kit + the connectors from Step 1
- **Approvals:** require approval for every send, post, payment or change
- **Instructions** (paste):
  ```
  You run the "Salon & Barber Chair Utilization (Hot Springs)" workflow for this business on schedule (Weekly, Monday; daily fill-in check). Use the hs-salon-chair-utilization skill and the OpenWorks tools for every number. Get data from Square using connections_status to pick the route. Produce: a one-sentence summary, a table of key numbers, and the items waiting for approval. Never send, post, pay or change anything yourself. Queue it for the owner's approval. If data is missing or thin, say exactly what's missing.
  ```

**Claude:** create a **scheduled task** with the same timing and paste the same instructions.

## Step 4: First run on your data
1. Run it by hand once: *"Run the Salon & Barber Chair Utilization (Hot Springs) for this week using my real data."*
2. Compare 2–3 numbers against something the owner already trusts (a bank statement, the POS report).
3. Fix any column or date-range mismatches (see [Input format](#input-format)).
4. Approve or reject the queued items together, so the owner sees how approvals work.

## Weekly routine
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_salon_rebook`.
3. Draft fill-in offers only for `text_offer_ok` clients; queue for approval.

Typical time: **10–20 minutes** of owner review per run.

## What never happens automatically
- Every text approved; consent + quiet hours enforced
- Honor STOP immediately
- Messages, posts, payments and changes to your systems are only **queued**. The owner approves each one (`list_pending_approvals` → `decide_approval`), and every decision goes in the audit log.
- No passwords, API keys, card or bank numbers are ever typed into the chat.

## Prompts you can copy
- *"Run the Salon & Barber Chair Utilization (Hot Springs) for this week."*
- *"Show only what needs my approval."*
- *"Compare this week to last week and explain the biggest change in one sentence."*
- *"Which inputs are missing or look wrong?"*
- *"Start a pilot for this workflow with metrics "Chair utilization %", "60-day rebook rate"."*

## Input format
These are the fields the tools expect. The demo file `demo-data/demo.json` has a full example. CSV exports are mapped to these fields automatically or by the AI.

| Field | What it is | Example (demo data) |
|---|---|---|
| `visits_by_client` | map of name → value | `{"Ava": ["2026-08-01", "2026-09-05", "2026-10-08"], "Ben": ["2026-06-01", "2026-07-02"]…` |
| `today` | text | `"2026-12-02"` |
| `contacts` | list of records with fields: `name`, `sms_consent` | `[{"name": "Ben", "sms_consent": true}, {"name": "Dee", "sms_consent": false}, {"name": …` |
| `capacity_hours` | map of name → value | `{"Jess": 36, "Mo": 30}` |
| `booked_hours` | map of name → value | `{"Jess": 31, "Mo": 18}` |

## Your data
Client names and phone numbers stay in the booking system.

## Measure the result (pilot)
Write down the "before" numbers on day one and measure the same way afterward. Full method: [pilot/PILOT_PLAN.md](../pilot/PILOT_PLAN.md).

| Measure | Before | After | How measured (same both times) |
|---|---|---|---|
| Chair utilization % | | | |
| 60-day rebook rate | | | |

In chat: *"Start a pilot for [business] using workflow \"Salon & Barber Chair Utilization (Hot Springs)\" with metrics "Chair utilization %", "60-day rebook rate"."* Then record "baseline" now and "after" later. *"Show the pilot report"* gives you a before/after table you can share once the owner signs [the consent form](../pilot/CONSENT_FORM.md).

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
Needs 3+ months of visit history.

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
| `hs_salon_rebook` | Rebook interval, overdue clients (only those with SMS consent get offers), empty chair hours by stylist. | `visits_by_client` (object), `today` (string), `contacts` (array), `hour` (integer), `capacity_hours` (object), `booked_hours` (object) |

Shared tools available in every workflow: `connections_status`, `live_status`, `live_pull`, `list_pending_approvals`, `decide_approval`, `pilot_start`, `pilot_measure`, `pilot_report`.
