# Competitor Price Benchmark

**See where your prices sit against nearby competitors and get capped, margin-safe suggestions.**

| | |
|---|---|
| Who it's for | Restaurants, salons, car washes, entertainment venues and service businesses with a public price list. |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Monthly, first Monday |
| Connects to | Web research, POS item sales |
| Main result to measure | Margin per item; time to reprice (reference: 5 days -> 1-2 hours) |

## The problem, in the owner's words
"I haven't changed my menu prices in two years because I don't know what everyone else charges."

## What you get
A price grid (you vs. market low/median/high) and suggested moves capped at 10%, never below your margin floor.

## What you need before you start
- Your price list and unit costs
- 3-6 competitors (the skill researches their public menus/prices)

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| Square | Square's remote MCP server `https://mcp.squareup.com/mcp` (sign in with Square) | Transactions, Item Sales and Payouts exports | read scopes only; anything that changes Square needs approval |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `competitor-pricing` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Competitor Price Benchmark". Give it the `competitor-pricing` skill, set the schedule (**Monthly, first Monday**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Monthly, first Monday.

## Try it with the demo data
> Use the competitor-pricing skill on 12-competitor-price-benchmark/demo-data and suggest price changes.

The demo business is fictional.

## Run it yourself (the routine)
1. Research competitor public prices; record source and date for each.
2. Call `pricing_grid` then `pricing_suggestions`.
3. Present the grid and suggestions with sources. Owner decides.

## What never happens automatically
- Owner approves every price change

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Public competitor prices; your costs stay private.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Margin per item; time to reprice (reference: 5 days -> 1-2 hours) | | |
| Sales volume after changes | | |

## Quality checks (evals)
```powershell
pytest 12-competitor-price-benchmark -v
```

## Limits
Online menus can be out of date; always show the date checked.

## 60-minute workshop outline
1. 10 min: pick competitors
2. 20 min: research together
3. 20 min: grid + suggestions
4. 10 min: decide changes

## Tools this workflow uses
`pricing_grid`, `pricing_suggestions`
