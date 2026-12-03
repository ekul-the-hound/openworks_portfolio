# Content Studio & Local SEO

**A week of posts in your voice, Google Business updates and review replies - you just swipe approve.**

| | |
|---|---|
| **Who it's for** | Restaurants, shops, salons and service businesses that rely on local customers. |
| **Time to set up** | about 5 minutes with demo data · 15–30 minutes on your own data |
| **Runs on** | ChatGPT Business (plugin + Workspace Agent) or Claude (plugin / connector) |
| **Reads from** | Square, Shopify |
| **Schedule** | Weekly plan Thursday 3pm; review check daily |
| **Main result** | Calls, direction requests and bookings from Google Business Profile |

**Contents:** [Problem](#the-problem) · [Quick start](#5-minute-quick-start-demo-data) · [Checklist](#before-you-start-checklist) · [Data](#step-1-get-your-data-in-pick-one-route-per-system) · [Install](#step-2-install-the-plugin) · [Schedule](#step-3-put-it-on-a-schedule) · [First run](#step-4-first-run-on-your-data) · [Routine](#weekly-routine) · [Approvals](#what-never-happens-automatically) · [Prompts](#prompts-you-can-copy) · [Inputs](#input-format) · [Measure](#measure-the-result-pilot) · [Troubleshooting](#troubleshooting) · [Tools](#tool-reference)

## The problem
"I know I should post and answer reviews. I just never have time, and when I do it sounds like a robot."

## What you get
A weekly post plan driven by what's overstocked, local events and weather; captions sized per platform; a Google Business Profile post; drafted review replies (complaints go to you).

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
   pytest 05-content-studio-local-seo -v
   ```
3. **Connect the server to your AI app** (pick one):
   - *Claude Desktop:* add the `openworks` block from the main README to `%APPDATA%\Claude\claude_desktop_config.json`, then restart Claude.
   - *ChatGPT desktop app:* open the `D:\openworks` folder in the app (it reads `.agents/plugins/marketplace.json`) and enable **openworks-workflow-kit**.
   - *ChatGPT on the web:* see [docs/REMOTE_SERVER_AND_LOGIN.md](../docs/REMOTE_SERVER_AND_LOGIN.md).
4. **Paste this prompt:**
   > Use the content-studio skill with 05-content-studio-local-seo/demo-data to plan next week's posts.

   You should get a one-sentence answer, a table of numbers, and any items waiting for approval. Nothing is sent anywhere.

## Before you start (checklist)
- [ ] Owner is present and can sign in to their own accounts
- [ ] ChatGPT **Business** workspace (OpenWorks businesses get 3 months free) or Claude Pro/Team/Enterprise
- [ ] Python 3.10+ installed (only for the local server; not needed with a hosted server)
- [ ] 10-20 past posts (to learn your voice)
- [ ] Inventory or specials list
- [ ] Google Business Profile access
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
4. Start a new chat, then **+** → turn on **openworks-workflow-kit**. Type *"use the content-studio skill"* to confirm it loads.

**Claude**
1. Claude Code: `/plugin marketplace add D:\openworks` then `/plugin install openworks-workflow-kit@openworks`.
2. Claude Desktop: add the MCP block from the main README and upload `skills/content-studio/SKILL.md` under **Settings → Capabilities → Skills**.
3. Remote: **Settings → Connectors → Add custom connector** with your hosted URL.

## Step 3: Put it on a schedule
**ChatGPT:** **Agents → New workspace agent**
- **Name:** Content Studio & Local SEO
- **Schedule:** Weekly plan Thursday 3pm; review check daily
- **Tools:** openworks-workflow-kit + the connectors from Step 1
- **Approvals:** require approval for every send, post, payment or change
- **Instructions** (paste):
  ```
  You run the "Content Studio & Local SEO" workflow for this business on schedule (Weekly plan Thursday 3pm; review check daily). Use the content-studio skill and the OpenWorks tools for every number. Get data from Square, Shopify using connections_status to pick the route. Produce: a one-sentence summary, a table of key numbers, and the items waiting for approval. Never send, post, pay or change anything yourself. Queue it for the owner's approval. If data is missing or thin, say exactly what's missing.
  ```

**Claude:** create a **scheduled task** with the same timing and paste the same instructions.

## Step 4: First run on your data
1. Run it by hand once: *"Run the Content Studio & Local SEO for this week using my real data."*
2. Compare 2–3 numbers against something the owner already trusts (a bank statement, the POS report).
3. Fix any column or date-range mismatches (see [Input format](#input-format)).
4. Approve or reject the queued items together, so the owner sees how approvals work.

## Weekly routine
1. Call `content_voice_profile` on past posts and keep the profile.
2. Call `content_ideas` with inventory, events and weather.
3. Draft captions in the owner's voice; call `content_queue_post` per post (they wait for approval).
4. Draft one `content_gbp_post` per week.
5. For new reviews, call `content_review_reply`; escalate low ratings.

Typical time: **10–20 minutes** of owner review per run.

## What never happens automatically
- Every post is approved before it's scheduled
- 1-2 star reviews are never answered automatically
- No offers or prices the owner didn't provide
- Messages, posts, payments and changes to your systems are only **queued**. The owner approves each one (`list_pending_approvals` → `decide_approval`), and every decision goes in the audit log.
- No passwords, API keys, card or bank numbers are ever typed into the chat.

## Prompts you can copy
- *"Run the Content Studio & Local SEO for this week."*
- *"Show only what needs my approval."*
- *"Compare this week to last week and explain the biggest change in one sentence."*
- *"Which inputs are missing or look wrong?"*
- *"Start a pilot for this workflow with metrics "Calls, direction requests and bookings from Google Business Profile", "Review response rate and time; posts per week"."*

## Input format
These are the fields the tools expect. The demo file `demo-data/demo.json` has a full example. CSV exports are mapped to these fields automatically or by the AI.

| Field | What it is | Example (demo data) |
|---|---|---|
| `past_posts` | list | `["Fresh peach pie is BACK this weekend! Come early 🍑", "Rainy days call for soup. Tomat…` |
| `inventory` | map of name → record (`on_hand`, `weekly_sales`) | `{"peaches": {"on_hand": 300, "weekly_sales": 100}, "candles": {"on_hand": 40, "weekly_s…` |
| `events` | list | `["Downtown Art Walk Friday"]` |
| `weather` | text | `"Rain Saturday"` |
| `reviews` | list of records with fields: `stars`, `name`, `text` | `[{"stars": 5, "name": "Ann", "text": "Best pie in town"}, {"stars": 1, "name": "Rob", "…` |

## Your data
Public posts and reviews. Reviewer names only as shown publicly.

## Measure the result (pilot)
Write down the "before" numbers on day one and measure the same way afterward. Full method: [pilot/PILOT_PLAN.md](../pilot/PILOT_PLAN.md).

| Measure | Before | After | How measured (same both times) |
|---|---|---|---|
| Calls, direction requests and bookings from Google Business Profile | | | |
| Review response rate and time; posts per week | | | |

In chat: *"Start a pilot for [business] using workflow \"Content Studio & Local SEO\" with metrics "Calls, direction requests and bookings from Google Business Profile", "Review response rate and time; posts per week"."* Then record "baseline" now and "after" later. *"Show the pilot report"* gives you a before/after table you can share once the owner signs [the consent form](../pilot/CONSENT_FORM.md).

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
Image generation should use the owner's real photos where possible.

## 60-minute workshop outline (teach the owner to run it alone)
1. 10 min: look at your Google profile like a customer
2. 15 min: build your voice profile
3. 20 min: plan + approve next week
4. 10 min: answer 3 reviews together
5. 5 min: schedule

## Tool reference
| Tool | What it does | Inputs |
|---|---|---|
| `content_voice_profile` | Learn the owner's tone (length, emoji, exclamations, favorite words) from past posts. | `past_posts` (array) |
| `content_ideas` | Post ideas from overstock, local events and weather. inventory: {item: {on_hand, weekly_sales}}. | `inventory` (object), `events` (array), `weather` (string) |
| `content_queue_post` | Fit a caption to the platform and QUEUE it for owner approval (not published). | `platform` (string), `caption` (string), `when` (string) |
| `content_gbp_post` | Draft a Google Business Profile post and QUEUE it for approval. | `offer` (string), `when` (string), `cta` (string (optional)), `url` (string (optional)) |
| `content_review_reply` | Draft a reply to a review; 1-2 star reviews are escalated to the owner. | `stars` (integer), `name` (string), `text` (string) |

Shared tools available in every workflow: `connections_status`, `live_status`, `live_pull`, `list_pending_approvals`, `decide_approval`, `pilot_start`, `pilot_measure`, `pilot_report`.
