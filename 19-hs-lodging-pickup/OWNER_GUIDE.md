# Hotel & B&B Pickup and Group-Block Manager (Hot Springs)

**See which nights are filling faster or slower than last year and set rates and minimum stays before race weekends.**

> **Built for Hot Springs, AR.** Uses the shared Hot Springs demand calendar: Oaklawn race days and stakes (2026–27 meet), lake season, the Jan–Feb lull, holidays and your own local-events list.

| | |
|---|---|
| Who it's for | Independent hotels, motels, inns and B&Bs. |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Daily 7am |
| Connects to | PMS export, Square (F&B), QuickBooks (deposits) |
| Main result to measure | RevPAR vs last year |

## The problem, in the owner's words
"I set Derby weekend rates the same week I always do, and we sold out at last year's price a month early."

## What you get
Daily pace vs last year with recommendations, group-block drafts with release dates, and a housekeeping staffing number.

## How this goes beyond today's tools
**What's out there now:** Big-brand revenue systems (IDeaS etc.) are priced for chains; small properties mostly price by gut.

**What this adds:** Brings revenue-management logic to a 20-room property: pace vs last year x the Hot Springs calendar -> rate floors and 2-night minimums, plus group-block contracts and housekeeping staffing from the same data.

## What you need before you start
- Rooms on the books by night (PMS export)
- Same-time-last-year on the books
- Departures/stayovers

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| QuickBooks Online | the **Intuit QuickBooks** plugin (ChatGPT) or **QuickBooks** connector (Claude) | P&L, A/R Aging Detail, Transaction Detail exports | draft-only: the AI never posts entries |
| Square | Square's remote MCP server `https://mcp.squareup.com/mcp` (sign in with Square) | Transactions, Item Sales and Payouts exports | read scopes only; anything that changes Square needs approval |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `hs-lodging-pickup` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Hotel & B&B Pickup and Group-Block Manager (Hot Springs)". Give it the `hs-lodging-pickup` skill, set the schedule (**Daily 7am**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Daily 7am.

## Try it with the demo data
> Use the hs-lodging-pickup skill on 19-hs-lodging-pickup/demo-data.

The demo business is fictional.

## Run it yourself (the routine)
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_lodging_pace` for the next 60 nights.
3. List the top 5 actions (rate floor, min stay, visibility).
4. Call `hs_lodging_housekeeping` for tomorrow.

## What never happens automatically
- Rate changes and group contracts are approved by the owner

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Aggregate room counts only.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| RevPAR vs last year | | |
| Housekeeping labor per occupied room | | |

## Quality checks (evals)
```powershell
pytest 19-hs-lodging-pickup -v
```

## Limits
Needs last year's pace data for the strongest signal.

## 60-minute workshop outline
1. 10 min: what this costs you today (baseline number)
2. 15 min: connect QuickBooks/Square/Shopify or drop in exports
3. 20 min: run it live on your own data
4. 10 min: set the schedule and approval rules
5. 5 min: pick the number we compare in 4 weeks

## Tools this workflow uses
`hs_demand_calendar`, `hs_lodging_pace`, `hs_lodging_housekeeping`
