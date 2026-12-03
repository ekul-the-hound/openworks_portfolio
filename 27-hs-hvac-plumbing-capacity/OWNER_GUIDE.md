# HVAC & Plumbing Capacity Planner (Hot Springs)

**Forecast calls from the weather, stop buying leads you can't run, and sell maintenance agreements on slow days.**

> **Built for Hot Springs, AR.** Uses the shared Hot Springs demand calendar: Oaklawn race days and stakes (2026–27 meet), lake season, the Jan–Feb lull, holidays and your own local-events list.

| | |
|---|---|
| Who it's for | HVAC and plumbing contractors (often on Jobber, Housecall Pro or QuickBooks rather than ServiceTitan). |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Daily 6am |
| Connects to | QuickBooks invoices, Jobber/Housecall Pro export, weather forecast |
| Main result to measure | Agreement renewal rate |

## The problem, in the owner's words
"During the July heat wave I paid for Google leads I couldn't get to for 5 days."

## What you get
A 7-day call forecast from heat/freeze, a capacity alert with ad advice, and a ranked list of customers to offer maintenance agreements.

## How this goes beyond today's tools
**What's out there now:** ServiceTitan's AI targets larger shops; only about 12% of contractors have AI in daily operations (ServiceTitan survey).

**What this adds:** Weather-driven demand tied directly to tech capacity and ad spend (works with weekly-ad-review), plus agreement targeting from QuickBooks invoice history - for shops too small for enterprise FSM AI.

## What you need before you start
- Average calls/day
- 7-day high/low forecast
- Number of techs
- Customer list with 24-month spend and equipment age

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| QuickBooks Online | the **Intuit QuickBooks** plugin (ChatGPT) or **QuickBooks** connector (Claude) | P&L, A/R Aging Detail, Transaction Detail exports | draft-only: the AI never posts entries |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `hs-hvac-plumbing-capacity` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "HVAC & Plumbing Capacity Planner (Hot Springs)". Give it the `hs-hvac-plumbing-capacity` skill, set the schedule (**Daily 6am**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Daily 6am.

## Try it with the demo data
> Use the hs-hvac-plumbing-capacity skill on 27-hs-hvac-plumbing-capacity/demo-data.

The demo business is fictional.

## Run it yourself (the routine)
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_hvac_capacity` with the forecast.
3. Over capacity: recommend pausing lead ads; slow days: push agreements.

## What never happens automatically
- Ad changes and campaigns approved by the owner

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Customer names/addresses from QuickBooks.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Agreement renewal rate | | |
| Gross margin per job | | |

## Quality checks (evals)
```powershell
pytest 27-hs-hvac-plumbing-capacity -v
```

## Limits
Weather multipliers are starting points; calibrate with your call logs.

## 60-minute workshop outline
1. 10 min: what this costs you today (baseline number)
2. 15 min: connect QuickBooks/Square/Shopify or drop in exports
3. 20 min: run it live on your own data
4. 10 min: set the schedule and approval rules
5. 5 min: pick the number we compare in 4 weeks

## Tools this workflow uses
`hs_demand_calendar`, `hs_hvac_capacity`, `trades_estimate`
