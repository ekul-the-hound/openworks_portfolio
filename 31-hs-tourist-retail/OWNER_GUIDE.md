# Tourist Retail Merchandising Planner (Hot Springs)

**Staff and stock for race weekends and summer, mark down what doesn't move, settle consignors fast.**

> **Built for Hot Springs, AR.** Uses the shared Hot Springs demand calendar: Oaklawn race days and stakes (2026–27 meet), lake season, the Jan–Feb lull, holidays and your own local-events list.

| | |
|---|---|
| Who it's for | Gift, crystal/gem and antique shops and galleries on Central Ave and Bathhouse Row. |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Weekly, Thursday |
| Connects to | Square, Shopify |
| Main result to measure | Sell-through % |

## The problem, in the owner's words
"Summer Saturdays I'm alone at the register with a line out the door."

## What you get
Hourly staffing for any date from the demand calendar, sell-through by SKU, consignment settlements and a check of product claims.

## How this goes beyond today's tools
**What's out there now:** Square/Shopify reports show sales by item.

**What this adds:** Event-aware staffing plus consignment settlement and product-claim checks (no healing claims, disclose gemstone treatments) for Shopify listings.

## Compliance notes
FTC Jewelry Guides; sales tax on online orders. These are pointers, not legal advice.

## What you need before you start
- Sales by hour and SKU (Square/Shopify)
- Units received
- Consignment sales

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| Square | Square's remote MCP server `https://mcp.squareup.com/mcp` (sign in with Square) | Transactions, Item Sales and Payouts exports | read scopes only; anything that changes Square needs approval |
| Shopify | the **Shopify** plugin (ChatGPT) or connector (Claude); approve the access level in Shopify admin | Orders, Products and Inventory exports | read scopes only; never hand-make API tokens for AI tools |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `hs-tourist-retail` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Tourist Retail Merchandising Planner (Hot Springs)". Give it the `hs-tourist-retail` skill, set the schedule (**Weekly, Thursday**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Weekly, Thursday.

## Try it with the demo data
> Use the hs-tourist-retail skill on 31-hs-tourist-retail/demo-data.

The demo business is fictional.

## Run it yourself (the routine)
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_retail_plan` for the coming weekend.
3. Monthly: `hs_retail_consignment`.
4. Lint new listings with kind=gem_claims.

## What never happens automatically
- Schedules, markdowns and listings approved by the owner

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Sales data only.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Sell-through % | | |
| Sales per labor hour | | |

## Quality checks (evals)
```powershell
pytest 31-hs-tourist-retail -v
```

## Limits
Results depend on the quality of the exports; start with 4–8 weeks of history.

## 60-minute workshop outline
1. 10 min: what this costs you today (baseline number)
2. 15 min: connect QuickBooks/Square/Shopify or drop in exports
3. 20 min: run it live on your own data
4. 10 min: set the schedule and approval rules
5. 5 min: pick the number we compare in 4 weeks

## Tools this workflow uses
`hs_demand_calendar`, `hs_retail_plan`, `hs_retail_consignment`, `compliance_lint`
