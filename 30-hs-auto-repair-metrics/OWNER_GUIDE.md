# Auto Repair Margin & Comeback Tracker (Hot Springs)

**Know your real labor rate, which tech has comebacks and which declined work to follow up.**

> **Built for Hot Springs, AR.** Uses the shared Hot Springs demand calendar: Oaklawn race days and stakes (2026–27 meet), lake season, the Jan–Feb lull, holidays and your own local-events list.

| | |
|---|---|
| Who it's for | Auto repair and tire shops. |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Weekly, Monday |
| Connects to | Shop software export, QuickBooks |
| Main result to measure | Effective labor rate |

## The problem, in the owner's words
"I charge $120 an hour but I'm not making $120 an hour."

## What you get
Effective labor rate, comeback % by tech, parts margin and a consent-gated declined-service follow-up list.

## How this goes beyond today's tools
**What's out there now:** Shop-management systems (Tekmetric, Shopmonkey) have reports; few owners read them.

**What this adds:** Turns repair orders into three numbers an owner acts on weekly, and drafts follow-ups only for customers who consented.

## What you need before you start
- Repair orders (tech, labor sales, billed hours, parts sales/cost, comeback)
- Hours clocked

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| QuickBooks Online | the **Intuit QuickBooks** plugin (ChatGPT) or **QuickBooks** connector (Claude) | P&L, A/R Aging Detail, Transaction Detail exports | draft-only: the AI never posts entries |
| Square | Square's remote MCP server `https://mcp.squareup.com/mcp` (sign in with Square) | Transactions, Item Sales and Payouts exports | read scopes only; anything that changes Square needs approval |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `hs-auto-repair-metrics` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Auto Repair Margin & Comeback Tracker (Hot Springs)". Give it the `hs-auto-repair-metrics` skill, set the schedule (**Weekly, Monday**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Weekly, Monday.

## Try it with the demo data
> Use the hs-auto-repair-metrics skill on 30-hs-auto-repair-metrics/demo-data.

The demo business is fictional.

## Run it yourself (the routine)
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_auto_shop_metrics`.
3. Use `inventory_reorder_list` for tires.

## What never happens automatically
- Customer follow-ups approved and consent-checked

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Customer data stays in the shop system.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Effective labor rate | | |
| Comeback % | | |

## Quality checks (evals)
```powershell
pytest 30-hs-auto-repair-metrics -v
```

## Limits
Comebacks must be tagged on ROs.

## 60-minute workshop outline
1. 10 min: what this costs you today (baseline number)
2. 15 min: connect QuickBooks/Square/Shopify or drop in exports
3. 20 min: run it live on your own data
4. 10 min: set the schedule and approval rules
5. 5 min: pick the number we compare in 4 weeks

## Tools this workflow uses
`hs_demand_calendar`, `hs_auto_shop_metrics`, `inventory_reorder_list`
