# Bar, Brewery & Distillery Beverage Program (Hot Springs)

**Find over-pours and shrink by SKU, order the right kegs for race weekends, and check promos before they post.**

> **Built for Hot Springs, AR.** Uses the shared Hot Springs demand calendar: Oaklawn race days and stakes (2026–27 meet), lake season, the Jan–Feb lull, holidays and your own local-events list.

| | |
|---|---|
| Who it's for | Bars, breweries, distilleries and wine bars (Central Ave and downtown). |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Weekly, Sunday night after counts |
| Connects to | Square, QuickBooks, inventory sheet |
| Main result to measure | Pour-cost variance (points) |

## The problem, in the owner's words
"Our pour cost crept from 19% to 24% and I don't know which bottles."

## What you get
Weekly pour-cost variance by SKU, an event-weekend keg/case order and a promo check against common alcohol-advertising problems.

## How this goes beyond today's tools
**What's out there now:** Inventory apps (BevSpot, Backbar) count bottles; POS shows sales.

**What this adds:** Joins POS sales, counts and QuickBooks invoices to pinpoint which SKUs leak; scales orders by the Hot Springs calendar; lints promotions before the owner reviews them.

## Compliance notes
Arkansas ABC permits and advertising rules; TCPA for SMS clubs. These are pointers, not legal advice.

## What you need before you start
- Item sales (Square)
- Weekly counts in oz/units
- Invoices/received (QuickBooks)
- Promo text

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| Square | Square's remote MCP server `https://mcp.squareup.com/mcp` (sign in with Square) | Transactions, Item Sales and Payouts exports | read scopes only; anything that changes Square needs approval |
| QuickBooks Online | the **Intuit QuickBooks** plugin (ChatGPT) or **QuickBooks** connector (Claude) | P&L, A/R Aging Detail, Transaction Detail exports | draft-only: the AI never posts entries |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `hs-bar-beverage` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Bar, Brewery & Distillery Beverage Program (Hot Springs)". Give it the `hs-bar-beverage` skill, set the schedule (**Weekly, Sunday night after counts**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Weekly, Sunday night after counts.

## Try it with the demo data
> Use the hs-bar-beverage skill on 20-hs-bar-beverage/demo-data.

The demo business is fictional.

## Run it yourself (the routine)
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_bar_pour_variance`; show the worst 5 SKUs.
3. Before race weekends/St. Patrick's, call `hs_bar_event_order`.
4. Run every promo through `compliance_lint` (kind=alcohol) before owner review.

## What never happens automatically
- Orders and promotions are approved by the owner
- Flagged promos are rewritten, not posted

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Product and sales data only.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Pour-cost variance (points) | | |
| Event-night sales per labor hour | | |

## Quality checks (evals)
```powershell
pytest 20-hs-bar-beverage -v
```

## Limits
The promo lint catches common problems; confirm specifics with Arkansas ABC rules.

## 60-minute workshop outline
1. 10 min: what this costs you today (baseline number)
2. 15 min: connect QuickBooks/Square/Shopify or drop in exports
3. 20 min: run it live on your own data
4. 10 min: set the schedule and approval rules
5. 5 min: pick the number we compare in 4 weeks

## Tools this workflow uses
`hs_demand_calendar`, `hs_bar_pour_variance`, `hs_bar_event_order`, `compliance_lint`
