# Lawn, Landscape & Pest Route Planner (Hot Springs)

**Tighter routes, more revenue per hour and clean application records.**

> **Built for Hot Springs, AR.** Uses the shared Hot Springs demand calendar: Oaklawn race days and stakes (2026–27 meet), lake season, the Jan–Feb lull, holidays and your own local-events list.

| | |
|---|---|
| Who it's for | Landscaping, lawn-care and pest-control companies. |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Monthly routes; weekly records check |
| Connects to | QuickBooks, Jobber export |
| Main result to measure | Revenue per route hour |

## The problem, in the owner's words
"My crews drive back and forth across town all day."

## What you get
Routes clustered by location, revenue per route hour, missing-field check on pesticide application records, and a spring hiring plan.

## How this goes beyond today's tools
**What's out there now:** Field-service apps schedule jobs; routing is often manual.

**What this adds:** Clusters recurring stops into dense routes, ties them to revenue from QuickBooks, and enforces application recordkeeping as part of the workflow.

## Compliance notes
Arkansas State Plant Board licensing and records. These are pointers, not legal advice.

## What you need before you start
- Recurring stops with lat/lon
- Route revenue and hours
- Application records

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| QuickBooks Online | the **Intuit QuickBooks** plugin (ChatGPT) or **QuickBooks** connector (Claude) | P&L, A/R Aging Detail, Transaction Detail exports | draft-only: the AI never posts entries |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `hs-lawn-pest-routes` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Lawn, Landscape & Pest Route Planner (Hot Springs)". Give it the `hs-lawn-pest-routes` skill, set the schedule (**Monthly routes; weekly records check**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Monthly routes; weekly records check.

## Try it with the demo data
> Use the hs-lawn-pest-routes skill on 29-hs-lawn-pest-routes/demo-data.

The demo business is fictional.

## Run it yourself (the routine)
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_lawn_routes`.
3. Fix any record with missing fields before filing.

## What never happens automatically
- Route changes approved by the owner

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Customer addresses stay in your system.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Revenue per route hour | | |
| Program retention | | |

## Quality checks (evals)
```powershell
pytest 29-hs-lawn-pest-routes -v
```

## Limits
Clustering ignores road layout; review routes on a map.

## 60-minute workshop outline
1. 10 min: what this costs you today (baseline number)
2. 15 min: connect QuickBooks/Square/Shopify or drop in exports
3. 20 min: run it live on your own data
4. 10 min: set the schedule and approval rules
5. 5 min: pick the number we compare in 4 weeks

## Tools this workflow uses
`hs_demand_calendar`, `hs_lawn_routes`
