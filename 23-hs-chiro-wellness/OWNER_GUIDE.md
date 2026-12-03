# Chiropractic & PT Care-Plan Adherence (Hot Springs)

**See where patients drop out of care plans and which hours to open or consolidate.**

> **Built for Hot Springs, AR.** Uses the shared Hot Springs demand calendar: Oaklawn race days and stakes (2026–27 meet), lake season, the Jan–Feb lull, holidays and your own local-events list.

| | |
|---|---|
| Who it's for | Chiropractic, physical therapy and wellness clinics. |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Weekly |
| Connects to | Practice software export, Square (packages) |
| Main result to measure | Plan completion rate |

## The problem, in the owner's words
"People feel better after visit 4 and vanish."

## What you get
Care-plan completion %, the average visit where people drop out, and schedule-template suggestions by hour.

## How this goes beyond today's tools
**What's out there now:** Practice software sends reminders.

**What this adds:** Finds the drop-off visit across de-identified plans, links it to hourly fill so the template matches demand, and drafts consent-gated reactivation messages.

## What you need before you start
- Care-plan summary (prescribed vs completed visits, active/inactive)
- Fill % by hour

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| Square | Square's remote MCP server `https://mcp.squareup.com/mcp` (sign in with Square) | Transactions, Item Sales and Payouts exports | read scopes only; anything that changes Square needs approval |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `hs-chiro-wellness` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Chiropractic & PT Care-Plan Adherence (Hot Springs)". Give it the `hs-chiro-wellness` skill, set the schedule (**Weekly**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Weekly.

## Try it with the demo data
> Use the hs-chiro-wellness skill on 23-hs-chiro-wellness/demo-data.

The demo business is fictional.

## Run it yourself (the routine)
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_chiro_adherence`.
3. Suggest a check-in at the visit before the typical drop-off.

## What never happens automatically
- Patient messages only with consent, through the clinic's system

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
De-identified counts.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Plan completion rate | | |
| Provider utilization % | | |

## Quality checks (evals)
```powershell
pytest 23-hs-chiro-wellness -v
```

## Limits
Aggregates only.

## 60-minute workshop outline
1. 10 min: what this costs you today (baseline number)
2. 15 min: connect QuickBooks/Square/Shopify or drop in exports
3. 20 min: run it live on your own data
4. 10 min: set the schedule and approval rules
5. 5 min: pick the number we compare in 4 weeks

## Tools this workflow uses
`hs_demand_calendar`, `hs_chiro_adherence`
