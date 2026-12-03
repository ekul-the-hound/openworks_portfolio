# Farm Market Planner

**Know what to pick, what to load and what to charge before every market.**

| | |
|---|---|
| **Who it's for** | Market farms, CSA farms and small growers selling at 1-4 farmers markets a week (restaurants, retail, service firms and manufacturers are OpenWorks' core, and farms count as small producers). |
| **Time to set up** | about 5 minutes with demo data · 15–30 minutes on your own data |
| **Runs on** | ChatGPT Business (plugin + Workspace Agent) or Claude (plugin / connector) |
| **Reads from** | Square |
| **Schedule** | Weekly, Sunday 6pm (Workspace Agent) + a post-market check-in Saturday 2pm |
| **Main result** | Shrink (% of produce hauled home or tossed) and sell-through % |

**Contents:** [Problem](#the-problem) · [Quick start](#5-minute-quick-start-demo-data) · [Checklist](#before-you-start-checklist) · [Data](#step-1-get-your-data-in-pick-one-route-per-system) · [Install](#step-2-install-the-plugin) · [Schedule](#step-3-put-it-on-a-schedule) · [First run](#step-4-first-run-on-your-data) · [Routine](#weekly-routine) · [Approvals](#what-never-happens-automatically) · [Prompts](#prompts-you-can-copy) · [Inputs](#input-format) · [Measure](#measure-the-result-pilot) · [Troubleshooting](#troubleshooting) · [Tools](#tool-reference)

## The problem
"I either sell out by 10am or haul half my tomatoes home to rot. I'm guessing every Saturday."

## What you get
A Sunday plan by text: a pick list, a truck load that fits, a likely/low/high sales range per crop and a price card. After market, one question: "what came home?"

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
   pytest 01-farm-market-planner -v
   ```
3. **Connect the server to your AI app** (pick one):
   - *Claude Desktop:* add the `openworks` block from the main README to `%APPDATA%\Claude\claude_desktop_config.json`, then restart Claude.
   - *ChatGPT desktop app:* open the `D:\openworks` folder in the app (it reads `.agents/plugins/marketplace.json`) and enable **openworks-workflow-kit**.
   - *ChatGPT on the web:* see [docs/REMOTE_SERVER_AND_LOGIN.md](../docs/REMOTE_SERVER_AND_LOGIN.md).
4. **Paste this prompt:**
   > Use the farm-market-planner skill with the demo data in 01-farm-market-planner/demo-data to build this Sunday's plan for a 300 lb truck.

   You should get a one-sentence answer, a table of numbers, and any items waiting for approval. Nothing is sent anywhere.

## Before you start (checklist)
- [ ] Owner is present and can sign in to their own accounts
- [ ] ChatGPT **Business** workspace (OpenWorks businesses get 3 months free) or Claude Pro/Team/Enterprise
- [ ] Python 3.10+ installed (only for the local server; not needed with a hosted server)
- [ ] Past market sales (Square/Shopify export or a simple Sheet: date, market, crop, brought, sold, price)
- [ ] Harvest on hand this week (rough counts are fine)
- [ ] Truck capacity in pounds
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
4. Start a new chat, then **+** → turn on **openworks-workflow-kit**. Type *"use the farm-market-planner skill"* to confirm it loads.

**Claude**
1. Claude Code: `/plugin marketplace add D:\openworks` then `/plugin install openworks-workflow-kit@openworks`.
2. Claude Desktop: add the MCP block from the main README and upload `skills/farm-market-planner/SKILL.md` under **Settings → Capabilities → Skills**.
3. Remote: **Settings → Connectors → Add custom connector** with your hosted URL.

## Step 3: Put it on a schedule
**ChatGPT:** **Agents → New workspace agent**
- **Name:** Farm Market Planner
- **Schedule:** Weekly, Sunday 6pm (Workspace Agent) + a post-market check-in Saturday 2pm
- **Tools:** openworks-workflow-kit + the connectors from Step 1
- **Approvals:** require approval for every send, post, payment or change
- **Instructions** (paste):
  ```
  You run the "Farm Market Planner" workflow for this business on schedule (Weekly, Sunday 6pm (Workspace Agent) + a post-market check-in Saturday 2pm). Use the farm-market-planner skill and the OpenWorks tools for every number. Get data from Square using connections_status to pick the route. Produce: a one-sentence summary, a table of key numbers, and the items waiting for approval. Never send, post, pay or change anything yourself. Queue it for the owner's approval. If data is missing or thin, say exactly what's missing.
  ```

**Claude:** create a **scheduled task** with the same timing and paste the same instructions.

## Step 4: First run on your data
1. Run it by hand once: *"Run the Farm Market Planner for this week using my real data."*
2. Compare 2–3 numbers against something the owner already trusts (a bank statement, the POS report).
3. Fix any column or date-range mismatches (see [Input format](#input-format)).
4. Approve or reject the queued items together, so the owner sees how approvals work.

## Weekly routine
1. Load the sales history and this week's on-hand counts.
2. Call `farm_sunday_plan` with crops (price, cost, weight, shelf_days), sales history, on-hand and truck capacity.
3. Show the pick list, the low/likely/high range per crop and the price card. Say plainly that ranges are estimates.
4. Flag fast-spoiling crops (shelf_days <= 3) where the load is close to the high end - suggest a markdown time.
5. After market, ask what came home and log sold = brought - came home. Report sell-through %.

Typical time: **10–20 minutes** of owner review per run.

## What never happens automatically
- Price changes on the price card are suggestions; the owner sets final prices
- Nothing is sent to customers by this workflow
- Messages, posts, payments and changes to your systems are only **queued**. The owner approves each one (`list_pending_approvals` → `decide_approval`), and every decision goes in the audit log.
- No passwords, API keys, card or bank numbers are ever typed into the chat.

## Prompts you can copy
- *"Run the Farm Market Planner for this week."*
- *"Show only what needs my approval."*
- *"Compare this week to last week and explain the biggest change in one sentence."*
- *"Which inputs are missing or look wrong?"*
- *"Start a pilot for this workflow with metrics "Shrink (% of produce hauled home or tossed) and sell-through %", "Pounds hauled home per market; hours spent planning"."*

## Input format
These are the fields the tools expect. The demo file `demo-data/demo.json` has a full example. CSV exports are mapped to these fields automatically or by the AI.

| Field | What it is | Example (demo data) |
|---|---|---|
| `crops` | list of records with fields: `name`, `price`, `cost`, `weight`, `shelf_days` | `[{"name": "tomatoes", "price": 3.5, "cost": 1.0, "weight": 1, "shelf_days": 3}, {"name"…` |
| `sales_history` | map of name → value | `{"tomatoes": [42, 50, 47, 55], "squash": [30, 28, 35, 31], "peaches": [60, 72, 65, 70]}` |
| `on_hand` | map of name → value | `{"tomatoes": 90, "squash": 80, "peaches": 120}` |
| `truck_capacity_lb` | number | `150` |

## Your data
Sales and harvest numbers only. No customer personal data. Stays in the owner's Sheet / workspace.

## Measure the result (pilot)
Write down the "before" numbers on day one and measure the same way afterward. Full method: [pilot/PILOT_PLAN.md](../pilot/PILOT_PLAN.md).

| Measure | Before | After | How measured (same both times) |
|---|---|---|---|
| Shrink (% of produce hauled home or tossed) and sell-through % | | | |
| Pounds hauled home per market; hours spent planning | | | |

In chat: *"Start a pilot for [business] using workflow \"Farm Market Planner\" with metrics "Shrink (% of produce hauled home or tossed) and sell-through %", "Pounds hauled home per market; hours spent planning"."* Then record "baseline" now and "after" later. *"Show the pilot report"* gives you a before/after table you can share once the owner signs [the consent form](../pilot/CONSENT_FORM.md).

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
Forecasts need at least 3-4 past markets per crop. New crops start with the owner's own guess.

## 60-minute workshop outline (teach the owner to run it alone)
1. 10 min: what shrink costs you (do the math on last month)
2. 15 min: get sales into one Sheet
3. 20 min: run the Sunday plan live on your own data
4. 10 min: set the weekly schedule + check-in
5. 5 min: decide what number we'll compare in 4 weeks

## Tool reference
| Tool | What it does | Inputs |
|---|---|---|
| `farm_sunday_plan` | Weekly market plan: pick list, truck load, low/likely/high forecast and price card. | `crops` (array), `sales_history` (object), `on_hand` (object), `truck_capacity_lb` (number) |
| `farm_forecast` | Forecast next market's sales for one crop as a low/likely/high range from past weekly sales. | `history` (array), `weather_factor` (number (optional)), `event_factor` (number (optional)), `season_factor` (number (optional)) |
| `farm_planting_plan` | Recommend plant more/keep/less per crop. season: {crop: {profit_per_bed, sell_through}}. | `season` (object) |

Shared tools available in every workflow: `connections_status`, `live_status`, `live_pull`, `list_pending_approvals`, `decide_approval`, `pilot_start`, `pilot_measure`, `pilot_report`.
