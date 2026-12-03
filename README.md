# OpenWorks Workflow Kit

**37 AI workflows that small-business owners can run themselves on ChatGPT Business or Claude: 16 general workflows plus 21 designed for the most common business types in Hot Springs, Arkansas. Each one has an owner guide, QuickBooks / Square / Shopify connection slots, demo data, automated quality checks and an approval step before anything is sent, paid or posted.**

Built for the way OpenWorks partners work: sit down with an owner, pick the problem *they* care about, set the workflow up together in an afternoon, and leave them able to run it on their own.

---

## Start here
| | |
|---|---|
| **[00 Connect Your Systems](00-connect-your-systems/OWNER_GUIDE.md)** | QuickBooks, Square, Shopify and Stripe: official connector → **live read-only API** → CSV export |
| **[Remote Server & Login](docs/REMOTE_SERVER_AND_LOGIN.md)** | Run the server for ChatGPT on the web or Claude remote connectors, with **OAuth sign-in** (Auth0/Entra/Okta) |
| **[Measured Pilot Kit](pilot/PILOT_PLAN.md)** | Prove a workflow with a real local business: same-day, look-back or 4-week before/after, plus consent form and report tool |
| **Any workflow's `OWNER_GUIDE.md`** | 5-minute demo quick start, checklist, data setup per system, ChatGPT/Claude install, schedule, prompts, input format, troubleshooting, workshop |

## The workflows

Each folder is self-contained: `OWNER_GUIDE.md`, `skills/<name>/SKILL.md`, `demo-data/` and `evals/`.

### Money in, money out
| # | Workflow | For | Result to measure |
|---|---|---|---|
| 02 | [Bookkeeping & Month-End Close](02-bookkeeping-month-end-close/OWNER_GUIDE.md) | Owner-run shops doing their own books | Hours to close; accountant follow-ups |
| 03 | [Collections & Cash Flow](03-collections-cash-flow/OWNER_GUIDE.md) | Service firms, contractors, wholesalers | Days sales outstanding |
| 07 | [PO / Shipment / Invoice Match](07-po-invoice-shipment-match/OWNER_GUIDE.md) | Product makers, wholesalers | $ billing errors caught |
| 08 | [Freight Overcharge Audit](08-freight-overcharge-audit/OWNER_GUIDE.md) | E-commerce, food producers | $ refunded per quarter |
| 11 | [Daily Cash Reconciliation](11-cash-reconciliation/OWNER_GUIDE.md) | Restaurants, franchisees, retail | Reconciliation time; unexplained variance |

### Stock, suppliers and prices
| # | Workflow | For | Result to measure |
|---|---|---|---|
| 09 | [Vendor Price Monitor](09-vendor-price-monitor/OWNER_GUIDE.md) | Sign shops, restaurants, contractors | Hours on price checks; $ saved |
| 10 | [Inventory & Reorder](10-inventory-reorder/OWNER_GUIDE.md) | Gift shops, boutiques, parts counters | Stockout days; inventory turns |
| 12 | [Competitor Price Benchmark](12-competitor-price-benchmark/OWNER_GUIDE.md) | Restaurants, salons, venues | Margin per item; time to reprice |
| 01 | [Farm Market Planner](01-farm-market-planner/OWNER_GUIDE.md) | Market and CSA farms | Shrink %; sell-through |

### Getting and keeping customers
| # | Workflow | For | Result to measure |
|---|---|---|---|
| 13 | [B2B Prospecting & Outreach](13-b2b-prospecting-outreach/OWNER_GUIDE.md) | Food producers, B2B services | Reply rate; new accounts |
| 14 | [After-Hours Lead Response](14-after-hours-lead-response/OWNER_GUIDE.md) | HVAC, plumbing, auto, med-spa | Minutes to first reply; lead→booking |
| 05 | [Content Studio & Local SEO](05-content-studio-local-seo/OWNER_GUIDE.md) | Any storefront | Calls and bookings from Google |
| 04 | [Weekly Ad Review](04-weekly-ad-review/OWNER_GUIDE.md) | Businesses running Meta/Google ads | Cost per sale from real sales |

### Running the operation
| # | Workflow | For | Result to measure |
|---|---|---|---|
| 06 | [Trades Estimating & Job Costing](06-trades-estimating-job-costing/OWNER_GUIDE.md) | Electricians, plumbers, GCs | Time to quote; win rate |
| 15 | [Ask the Binder](15-ask-the-binder-knowledge-base/OWNER_GUIDE.md) | Manufacturers, repair shops | Minutes to find a document |
| 16 | [Sales-vs-Labor Scheduling](16-sales-vs-labor-scheduling/OWNER_GUIDE.md) | Restaurants, retail | Labor % of sales |

**Why these:** most map directly to published small-business results, such as inventory dashboards, vendor price checks (hours down to 15–20 minutes), PO-to-shipping matching that caught chargebacks, voice-matched outreach (reply rate 20% → 75%), cash reconciliation (94% less time) and after-hours lead response. Those figures are the businesses' own reported numbers from OpenAI and Anthropic customer stories. They are not results of this kit, and each owner guide has a before/after table for measuring your own.

## Hot Springs, Arkansas: 21 workflows for 20 business types

Garland County has about 2,950 employer businesses plus about 8,800 one-person businesses (Census CBP and Nonemployer Statistics, 2023). Its economy runs on tourism (about 9.7 million visitors a year), health care and home services. These 20 workflows cover the business types that make up most of that economy. They were designed from scratch around one shared asset no vendor tool offers: a **Hot Springs demand calendar** (`hs_demand_calendar`) that combines the Oaklawn 2026–27 race meet and stakes (Arkansas Derby: April 10, 2027), lake season, the January–February lull, holidays and a local-events list with each business's own history.

| # | Workflow | Result to measure |
|---|---|---|
| 17 | [Restaurant Prime-Cost Forecaster](17-hs-restaurant-prime-cost/OWNER_GUIDE.md) | Prime cost %; forecast error |
| 18 | [Short-Term Rental Revenue & Compliance](18-hs-str-revenue-compliance/OWNER_GUIDE.md) | RevPAR vs comps; statement close days |
| 19 | [Hotel & B&B Pickup / Group Blocks](19-hs-lodging-pickup/OWNER_GUIDE.md) | RevPAR vs last year |
| 20 | [Bar, Brewery & Distillery Beverage Program](20-hs-bar-beverage/OWNER_GUIDE.md) | Pour-cost variance |
| 21 | [Medical Practice Access & A/R (PHI-free)](21-hs-medical-practice/OWNER_GUIDE.md) | Days in A/R; schedule fill |
| 22 | [Dental Production & Recall (PHI-free)](22-hs-dental-production/OWNER_GUIDE.md) | Production vs goal; recall % |
| 23 | [Chiropractic & PT Care-Plan Adherence](23-hs-chiro-wellness/OWNER_GUIDE.md) | Plan completion |
| 24 | [Bathhouse & Spa Yield / Gift Cards](24-hs-spa-bathhouse-yield/OWNER_GUIDE.md) | Revenue per treatment-room hour |
| 25 | [Salon & Barber Chair Utilization](25-hs-salon-chair-utilization/OWNER_GUIDE.md) | Chair utilization; rebook rate |
| 26 | [Real Estate Deadlines & Fair Housing Guard](26-hs-real-estate-guard/OWNER_GUIDE.md) | Days on market; missed deadlines |
| 27 | [HVAC & Plumbing Capacity Planner](27-hs-hvac-plumbing-capacity/OWNER_GUIDE.md) | Agreement renewals; margin/job |
| 28 | [Contractor Job Costing & Change Orders](28-hs-contractor-job-control/OWNER_GUIDE.md) | Job margin vs estimate |
| 29 | [Lawn, Landscape & Pest Routes](29-hs-lawn-pest-routes/OWNER_GUIDE.md) | Revenue per route hour |
| 30 | [Auto Repair Margin & Comebacks](30-hs-auto-repair-metrics/OWNER_GUIDE.md) | Effective labor rate; comebacks |
| 31 | [Tourist Retail Merchandising](31-hs-tourist-retail/OWNER_GUIDE.md) | Sell-through; sales per labor hour |
| 32 | [Marina & Boat Rental Fleet Ops](32-hs-marina-fleet/OWNER_GUIDE.md) | Revenue per boat-day |
| 33 | [Senior Care Census & Staffing](33-hs-senior-care-census/OWNER_GUIDE.md) | Occupancy; overtime |
| 34 | [Law Firm Trust Reconciliation & Deadlines](34-hs-law-firm-trust/OWNER_GUIDE.md) | Reconciled by the 10th |
| 35 | [Accounting Firm Multi-Client Close Board](35-hs-cpa-close-board/OWNER_GUIDE.md) | Clients closed by day 10 |
| 36 | [Gym & Studio Churn Early Warning](36-hs-fitness-churn/OWNER_GUIDE.md) | Monthly churn % |
| 37 | [Gym Owner & Personal Trainer Operations](37-hs-gym-trainer-ops/OWNER_GUIDE.md) | Package renewals; trainer utilization |

**Built-in guardrails for these industries:**
- Medical and dental workflows refuse patient data (ChatGPT Business has no BAA).
- Listing copy for STRs and real estate gets a Fair Housing check.
- Bar promotions get an alcohol-advertising check.
- Texts only go to people who agreed to them, and never during quiet hours.
- `check_eligibility` screens out SaaS, VC-backed and PE-owned businesses, which OpenWorks excludes.

The ranking is reasoned from verified Census sector totals plus tourism data. Counts for each individual business type in Garland County weren't available.

---

## Design rules (every workflow)

1. **The owner approves.** Messages, posts, payments, budget changes and price changes go to an approval queue. Complaints and 1–2 star reviews are never answered automatically. Texts only go to customers who agreed to receive them.
2. **Read-only first.** Connect accounting, POS and bank data read-only. No passwords, card numbers or bank numbers ever go into the AI.
3. **Honest about uncertainty.** Forecasts are ranges. When there isn't enough ad data, the workflow says "not enough data" instead of moving money. Low-confidence categories go to review.
4. **The math runs in code, not in the chat.** The AI calls tested tools for the numbers and writes the explanation.
5. **Decision support, not professional advice.** The tax estimate is a CPA worksheet, the code list is a reminder and not a compliance check, and scheduling follows local labor law.
6. **Owners can run it alone.** Every workflow has a 60-minute workshop outline and a "run it yourself" routine.

---

## How it's packaged (current for ChatGPT, December 2026)

Custom GPTs are being retired (December 11, 2026) and Agent Builder and hosted Evals shut down November 30, 2026, so this kit uses the formats that replaced them. The same formats run on Claude:

| Piece | ChatGPT | Claude |
|---|---|---|
| Instructions | Skill (`SKILL.md`, open Agent Skills standard) | Same `SKILL.md` |
| Tools | MCP server (86 tools) in a portable Agent Plugins 1.0 bundle (`dist/chatgpt-plugin/`) | Same server in a Claude plugin (`dist/claude-plugin/`) |
| Recurring runs | Workspace Agent with schedule + approvals | Scheduled task |
| Quality checks | `evals/` (pytest, portable) | Same |

```
openworks/                        ← this folder
├── 00-connect-your-systems/       ← QuickBooks / Square / Shopify setup
├── 01-… 16-  general workflows   17-… 37-  Hot Springs workflows
│   ├── OWNER_GUIDE.md            ← start here (setup, routine, approvals, workshop)
│   ├── skills/<name>/SKILL.md    ← instructions ChatGPT/Claude follow
│   ├── demo-data/demo.json       ← fictional business to practice on
│   └── evals/test_*.py           ← automated checks
├── openworks/                    ← Python engines + MCP server (86 tools)
│   └── platform/live.py, auth.py, pilot.py  ← live connectors, login, pilot
├── docs/REMOTE_SERVER_AND_LOGIN.md
├── pilot/                        ← pilot plan, consent form, measurement sheet, results
├── env.example                   ← template for your private .env (API keys)
├── Dockerfile                    ← hosted server
├── connections.example.json      ← where each business's systems are declared
├── dist/chatgpt-plugin/          ← plugin bundle for ChatGPT/Codex
├── dist/claude-plugin/           ← plugin bundle for Claude
├── tools/build.py                ← regenerates folders + bundles from tools/spec.py
└── tests/                        ← platform tests
```

---

## Quick start (Windows)

```powershell
git clone https://github.com/ekul-the-hound/openworks_portfolio D:\openworks
cd D:\openworks
powershell -ExecutionPolicy Bypass -File .\setup.ps1     # creates .venv, installs, runs demo + all tests
```

Run every workflow's tests at any time:

```powershell
.\.venv\Scripts\Activate.ps1
pytest -v
```

Run one workflow's tests: `pytest 07-po-invoice-shipment-match -v`

## Install in ChatGPT

`dist/chatgpt-plugin/` follows OpenAI's portable **Agent Plugins 1.0** layout: a root `plugin.json` with `$schema`, only the ten portable top-level fields, OpenAI settings under `extensions."com.openai"`, `onboardingSkill` pointing to `connect-business-systems`, plus `mcp.json` (with `$schema` and a transport `type` per server) and `skills/`. `python tools/build.py` checks this layout every time it runs.

- **Desktop / personal test:** this repo includes `.agents/plugins/marketplace.json`. Open the repo in the ChatGPT desktop app (or copy the entry into `~/.agents/plugins/marketplace.json`) and restart. The plugin runs the bundled server locally (`type: stdio`). Python and `pip install -r requirements.txt` are required.
- **Workspace (ChatGPT Business on the web):** host the server with login. Step-by-step instructions are in [docs/REMOTE_SERVER_AND_LOGIN.md](docs/REMOTE_SERVER_AND_LOGIN.md), and there's a `Dockerfile`. Then replace `mcp.json` with `mcp.remote.example.json` filled in. A workspace admin publishes it from **Plugins → Personal → ⋯ → Publish**.
- **Quick test without packaging:** **Plugins → + → Add custom MCP server**, then enter `https://<your-tunnel>/mcp`. Start the tunnel with `cloudflared tunnel --url http://localhost:8000`.

## Install in Claude

`dist/claude-plugin/` has `.claude-plugin/plugin.json`, `.mcp.json` and `skills/`. The repo root has `.claude-plugin/marketplace.json`, so Claude Code can install it with `/plugin marketplace add D:\openworks`, then `/plugin install openworks-workflow-kit@openworks`.

For Claude Desktop without the plugin system, add this to `%APPDATA%\Claude\claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "openworks": {
      "command": "D:\\openworks\\.venv\\Scripts\\python.exe",
      "args": ["-m", "openworks.server"],
      "env": { "PYTHONPATH": "D:\\openworks", "OPENWORKS_DB": "D:\\openworks\\openworks.db" }
    }
  }
}
```

---

## Status and roadmap

- [x] 37 workflows (16 general + 21 Hot Springs), 86 MCP tools, owner guides, skills, demo data, 133 automated checks
- [x] QuickBooks / Square / Shopify connection slots (official connector → adapter → CSV)
- [x] Plugin bundles in OpenAI's portable Agent Plugins 1.0 format and Claude's plugin format, validated on every build
- [x] Approval queue + audit log for every outbound action
- [x] Live read-only connectors for QuickBooks, Square, Shopify and Stripe (`live_status`, `live_pull`). Keys stay in a private `.env`, and write calls are blocked in code.
- [x] OAuth login for the remote server: JWT verification against any OIDC provider, an owner-only approval permission, and the server refuses to run publicly without login
- [x] Measured-pilot kit: plan, consent form, measurement sheet and `pilot_*` tools that produce a before/after report
- [x] First real pilot result with a local business (run with [pilot/PILOT_PLAN.md](pilot/PILOT_PLAN.md))
- [x] First live connection to a real account: **Stripe**
- [ ] Live connections to real QuickBooks, Square and Shopify accounts (tested against recorded API formats so far)
- [ ] Real Auth0 tenant sign-in end to end (tested with real JWTs and a real HTTP server so far)

**Still to verify before publishing:**
- the `policy` values in `.agents/plugins/marketplace.json` (OpenAI's docs name the fields; the values here are placeholders)
- vendor OAuth scope names
- local event dates other than Oaklawn's

License: MIT
