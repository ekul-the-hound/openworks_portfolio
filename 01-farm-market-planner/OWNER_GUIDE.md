# Farm Market Planner

**Know what to pick, what to load and what to charge before every market.**

| | |
|---|---|
| Who it's for | Market farms, CSA farms and small growers selling at 1-4 farmers markets a week (restaurants, retail, service firms and manufacturers are OpenWorks' core, and farms count as small producers). |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Weekly, Sunday 6pm (Workspace Agent) + a post-market check-in Saturday 2pm |
| Connects to | Google Sheets or Square/Shopify export, Gmail/SMS for the plan |
| Main result to measure | Shrink (% of produce hauled home or tossed) and sell-through % |

## The problem, in the owner's words
"I either sell out by 10am or haul half my tomatoes home to rot. I'm guessing every Saturday."

## What you get
A Sunday plan by text: a pick list, a truck load that fits, a likely/low/high sales range per crop and a price card. After market, one question: "what came home?"

## What you need before you start
- Past market sales (Square/Shopify export or a simple Sheet: date, market, crop, brought, sold, price)
- Harvest on hand this week (rough counts are fine)
- Truck capacity in pounds

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| Square | Square's remote MCP server `https://mcp.squareup.com/mcp` (sign in with Square) | Transactions, Item Sales and Payouts exports | read scopes only; anything that changes Square needs approval |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `farm-market-planner` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Farm Market Planner". Give it the `farm-market-planner` skill, set the schedule (**Weekly, Sunday 6pm (Workspace Agent) + a post-market check-in Saturday 2pm**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Weekly, Sunday 6pm (Workspace Agent) + a post-market check-in Saturday 2pm.

## Try it with the demo data
> Use the farm-market-planner skill with the demo data in 01-farm-market-planner/demo-data to build this Sunday's plan for a 300 lb truck.

The demo business is fictional.

## Run it yourself (the routine)
1. Load the sales history and this week's on-hand counts.
2. Call `farm_sunday_plan` with crops (price, cost, weight, shelf_days), sales history, on-hand and truck capacity.
3. Show the pick list, the low/likely/high range per crop and the price card. Say plainly that ranges are estimates.
4. Flag fast-spoiling crops (shelf_days <= 3) where the load is close to the high end - suggest a markdown time.
5. After market, ask what came home and log sold = brought - came home. Report sell-through %.

## What never happens automatically
- Price changes on the price card are suggestions; the owner sets final prices
- Nothing is sent to customers by this workflow

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Sales and harvest numbers only. No customer personal data. Stays in the owner's Sheet / workspace.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Shrink (% of produce hauled home or tossed) and sell-through % | | |
| Pounds hauled home per market; hours spent planning | | |

## Quality checks (evals)
```powershell
pytest 01-farm-market-planner -v
```

## Limits
Forecasts need at least 3-4 past markets per crop. New crops start with the owner's own guess.

## 60-minute workshop outline
1. 10 min: what shrink costs you (do the math on last month)
2. 15 min: get sales into one Sheet
3. 20 min: run the Sunday plan live on your own data
4. 10 min: set the weekly schedule + check-in
5. 5 min: decide what number we'll compare in 4 weeks

## Tools this workflow uses
`farm_sunday_plan`, `farm_forecast`, `farm_planting_plan`
