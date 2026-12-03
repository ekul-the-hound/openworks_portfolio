# Restaurant Prime-Cost Forecaster (Hot Springs)

**Forecast covers around race days and the January slowdown, then turn it into a prep list, an order and a schedule.**

> **Built for Hot Springs, AR.** Uses the shared Hot Springs demand calendar: Oaklawn race days and stakes (2026–27 meet), lake season, the Jan–Feb lull, holidays and your own local-events list.

| | |
|---|---|
| Who it's for | Independent restaurants and cafes (the largest part of Garland County's 317 accommodation & food-service businesses). |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Weekly, Monday 7am |
| Connects to | Square or Toast, QuickBooks (bills/vendors), vendor-price-monitor |
| Main result to measure | Prime cost % of sales vs target |

## The problem, in the owner's words
"Derby weekend we run out of everything and I'm short two cooks. In January I'm paying people to fold napkins."

## What you get
Monday: a 14-day covers forecast, an order draft from prep pars, a labor plan at your target labor %, and last week's prime cost vs. forecast.

## How this goes beyond today's tools
**What's out there now:** Toast IQ and Square analytics answer sales questions and build schedules from each restaurant's own history.

**What this adds:** Adds the shared Hot Springs demand calendar (race days, Arkansas Derby, lake season, Jan-Feb lull) on top of your own history, links forecast -> prep -> purchasing -> labor in one pass, and grades itself weekly (forecast error).

## Compliance notes
FLSA overtime and tip-pool rules apply to schedules; TCPA consent for any texts. These are pointers, not legal advice.

## What you need before you start
- Sales/covers by day for 8+ weeks (Square/Toast)
- Ingredient usage per cover for top items
- On-hand counts
- Average check, wage, target labor %

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| Square | Square's remote MCP server `https://mcp.squareup.com/mcp` (sign in with Square) | Transactions, Item Sales and Payouts exports | read scopes only; anything that changes Square needs approval |
| QuickBooks Online | the **Intuit QuickBooks** plugin (ChatGPT) or **QuickBooks** connector (Claude) | P&L, A/R Aging Detail, Transaction Detail exports | draft-only: the AI never posts entries |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `hs-restaurant-prime-cost` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Restaurant Prime-Cost Forecaster (Hot Springs)". Give it the `hs-restaurant-prime-cost` skill, set the schedule (**Weekly, Monday 7am**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Weekly, Monday 7am.

## Try it with the demo data
> Use the hs-restaurant-prime-cost skill with 17-hs-restaurant-prime-cost/demo-data to plan Derby week.

The demo business is fictional.

## Run it yourself (the routine)
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Average covers by weekday from the POS (8+ weeks).
3. Call `hs_restaurant_plan` -> forecast, order draft, labor plan.
4. Call out big dates by name (e.g. 'Arkansas Derby Saturday: +90%').
5. Monday: call `hs_restaurant_prime_cost` with last week's sales, COGS (QuickBooks bills) and labor; compare to target.

## What never happens automatically
- Purchase orders and the posted schedule are approved by the owner/manager
- No staff texts without consent

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Sales and cost aggregates; staff names only if the manager adds them.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Prime cost % of sales vs target | | |
| Forecast error (MAPE) by week | | |

## Quality checks (evals)
```powershell
pytest 17-hs-restaurant-prime-cost -v
```

## Limits
Event multipliers are starting estimates - tune them with your own results after each big weekend.

## 60-minute workshop outline
1. 10 min: what this costs you today (baseline number)
2. 15 min: connect QuickBooks/Square/Shopify or drop in exports
3. 20 min: run it live on your own data
4. 10 min: set the schedule and approval rules
5. 5 min: pick the number we compare in 4 weeks

## Tools this workflow uses
`hs_demand_calendar`, `hs_restaurant_plan`, `hs_restaurant_prime_cost`
