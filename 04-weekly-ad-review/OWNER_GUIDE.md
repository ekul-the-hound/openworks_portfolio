# Weekly Ad Review

**A plain-English answer every Monday: is my ad money working, and should I move any of it?**

| | |
|---|---|
| **Who it's for** | Local businesses spending $300-$10,000/month on Meta, Google or TikTok ads. |
| **Time to set up** | about 5 minutes with demo data · 15–30 minutes on your own data |
| **Runs on** | ChatGPT Business (plugin + Workspace Agent) or Claude (plugin / connector) |
| **Reads from** | Square, Shopify |
| **Schedule** | Weekly, Monday 7am |
| **Main result** | Cost per sale / return on ad spend (from real sales) |

**Contents:** [Problem](#the-problem) · [Quick start](#5-minute-quick-start-demo-data) · [Checklist](#before-you-start-checklist) · [Data](#step-1-get-your-data-in-pick-one-route-per-system) · [Install](#step-2-install-the-plugin) · [Schedule](#step-3-put-it-on-a-schedule) · [First run](#step-4-first-run-on-your-data) · [Routine](#weekly-routine) · [Approvals](#what-never-happens-automatically) · [Prompts](#prompts-you-can-copy) · [Inputs](#input-format) · [Measure](#measure-the-result-pilot) · [Troubleshooting](#troubleshooting) · [Tools](#tool-reference)

## The problem
"I spend $1,200 a month on Facebook and Google and I honestly can't tell you if it works."

## What you get
Monday brief: what each campaign cost and returned (using real sales, not just platform claims), whether there's enough data to conclude anything, and at most a few capped budget moves for you to approve.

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
   pytest 04-weekly-ad-review -v
   ```
3. **Connect the server to your AI app** (pick one):
   - *Claude Desktop:* add the `openworks` block from the main README to `%APPDATA%\Claude\claude_desktop_config.json`, then restart Claude.
   - *ChatGPT desktop app:* open the `D:\openworks` folder in the app (it reads `.agents/plugins/marketplace.json`) and enable **openworks-workflow-kit**.
   - *ChatGPT on the web:* see [docs/REMOTE_SERVER_AND_LOGIN.md](../docs/REMOTE_SERVER_AND_LOGIN.md).
4. **Paste this prompt:**
   > Use the weekly-ad-review skill on 04-weekly-ad-review/demo-data and give me this week's brief.

   You should get a one-sentence answer, a table of numbers, and any items waiting for approval. Nothing is sent anywhere.

## Before you start (checklist)
- [ ] Owner is present and can sign in to their own accounts
- [ ] ChatGPT **Business** workspace (OpenWorks businesses get 3 months free) or Claude Pro/Team/Enterprise
- [ ] Python 3.10+ installed (only for the local server; not needed with a hosted server)
- [ ] Ad platform reports (Meta, Google Ads, TikTok - export or connector)
- [ ] Sales by week (Square/Shopify/QuickBooks)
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
4. Start a new chat, then **+** → turn on **openworks-workflow-kit**. Type *"use the weekly-ad-review skill"* to confirm it loads.

**Claude**
1. Claude Code: `/plugin marketplace add D:\openworks` then `/plugin install openworks-workflow-kit@openworks`.
2. Claude Desktop: add the MCP block from the main README and upload `skills/weekly-ad-review/SKILL.md` under **Settings → Capabilities → Skills**.
3. Remote: **Settings → Connectors → Add custom connector** with your hosted URL.

## Step 3: Put it on a schedule
**ChatGPT:** **Agents → New workspace agent**
- **Name:** Weekly Ad Review
- **Schedule:** Weekly, Monday 7am
- **Tools:** openworks-workflow-kit + the connectors from Step 1
- **Approvals:** require approval for every send, post, payment or change
- **Instructions** (paste):
  ```
  You run the "Weekly Ad Review" workflow for this business on schedule (Weekly, Monday 7am). Use the weekly-ad-review skill and the OpenWorks tools for every number. Get data from Square, Shopify using connections_status to pick the route. Produce: a one-sentence summary, a table of key numbers, and the items waiting for approval. Never send, post, pay or change anything yourself. Queue it for the owner's approval. If data is missing or thin, say exactly what's missing.
  ```

**Claude:** create a **scheduled task** with the same timing and paste the same instructions.

## Step 4: First run on your data
1. Run it by hand once: *"Run the Weekly Ad Review for this week using my real data."*
2. Compare 2–3 numbers against something the owner already trusts (a bank statement, the POS report).
3. Fix any column or date-range mismatches (see [Input format](#input-format)).
4. Approve or reject the queued items together, so the owner sees how approvals work.

## Weekly routine
1. Pull last week's spend, clicks and conversions per campaign plus actual sales.
2. Call `ads_weekly_review` with campaigns, current spend and weekly budget.
3. If thin_data lists campaigns, say so plainly and keep their spend flat.
4. Write a 5-line brief: spend, sales, best/worst campaign, recommendation, what to test next.
5. For A/B tests, call `ads_sample_size` before starting and `ads_ab_test` before declaring a winner.

Typical time: **10–20 minutes** of owner review per run.

## What never happens automatically
- No budget changes without one-click owner approval
- Spend moves capped at +/-20% per week
- If data is thin, the answer is 'not enough data yet' - no moves
- Messages, posts, payments and changes to your systems are only **queued**. The owner approves each one (`list_pending_approvals` → `decide_approval`), and every decision goes in the audit log.
- No passwords, API keys, card or bank numbers are ever typed into the chat.

## Prompts you can copy
- *"Run the Weekly Ad Review for this week."*
- *"Show only what needs my approval."*
- *"Compare this week to last week and explain the biggest change in one sentence."*
- *"Which inputs are missing or look wrong?"*
- *"Start a pilot for this workflow with metrics "Cost per sale / return on ad spend (from real sales)", "Owner time reviewing ads; wasted spend cut"."*

## Input format
These are the fields the tools expect. The demo file `demo-data/demo.json` has a full example. CSV exports are mapped to these fields automatically or by the AI.

| Field | What it is | Example (demo data) |
|---|---|---|
| `campaigns` | map of name → record (`clicks`, `conv`, `value`) | `{"meta_prospecting": {"clicks": 1200, "conv": 30, "value": 60}, "google_search": {"clic…` |
| `current_spend` | map of name → value | `{"meta_prospecting": 400, "google_search": 400, "tiktok_test": 100}` |
| `weekly_budget` | number | `900` |

## Your data
Campaign metrics and aggregate sales. No customer-level data needed.

## Measure the result (pilot)
Write down the "before" numbers on day one and measure the same way afterward. Full method: [pilot/PILOT_PLAN.md](../pilot/PILOT_PLAN.md).

| Measure | Before | After | How measured (same both times) |
|---|---|---|---|
| Cost per sale / return on ad spend (from real sales) | | | |
| Owner time reviewing ads; wasted spend cut | | | |

In chat: *"Start a pilot for [business] using workflow \"Weekly Ad Review\" with metrics "Cost per sale / return on ad spend (from real sales)", "Owner time reviewing ads; wasted spend cut"."* Then record "baseline" now and "after" later. *"Show the pilot report"* gives you a before/after table you can share once the owner signs [the consent form](../pilot/CONSENT_FORM.md).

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
Most small accounts don't have enough conversions for strong conclusions - the workflow says so instead of guessing.

## 60-minute workshop outline (teach the owner to run it alone)
1. 10 min: what did you spend last month?
2. 15 min: connect ad + sales data
3. 20 min: read the first brief
4. 10 min: design one honest test
5. 5 min: schedule Mondays

## Tool reference
| Tool | What it does | Inputs |
|---|---|---|
| `ads_weekly_review` | Monday ad brief: honest 'not enough data' check, capped budget proposals for owner approval. | `campaigns` (object), `current_spend` (object), `weekly_budget` (number) |
| `ads_ab_test` | Two-proportion z-test; declares a winner only when significant at 5%. | `conv_a` (integer), `n_a` (integer), `conv_b` (integer), `n_b` (integer) |
| `ads_sample_size` | Visitors needed per variant to detect a relative lift (80% power, 5% significance). | `baseline_rate` (number), `lift` (number) |

Shared tools available in every workflow: `connections_status`, `live_status`, `live_pull`, `list_pending_approvals`, `decide_approval`, `pilot_start`, `pilot_measure`, `pilot_report`.
