# Trades Estimating & Job Costing

**Walk the job, talk into your phone, send a good/better/best quote the same day - and know which jobs make money.**

| | |
|---|---|
| Who it's for | Electricians, plumbers, HVAC, remodelers and general contractors with 1-20 techs. |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | On demand (quotes); daily invoice intake 6pm; monthly job-cost review |
| Connects to | Gmail (invoices), Google Drive/Dropbox job folders, QuickBooks, supplier portals |
| Main result to measure | Hours from site visit to quote sent; win rate |

## The problem, in the owner's words
"Quotes take me two nights a week, I forget the GFCI on half of them, and I don't know which jobs lose money."

## What you get
Same-day quotes from site notes or photos with three price tiers and a code reminder list; supplier quote PDFs turned into line items; subcontractor invoices filed to the right job with over-budget flags; monthly job-cost and win-rate review.

## What you need before you start
- Supplier price list (export/PDF)
- Past jobs: estimated vs actual hours
- Job list (number, address, customer)

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| QuickBooks Online | the **Intuit QuickBooks** plugin (ChatGPT) or **QuickBooks** connector (Claude) | P&L, A/R Aging Detail, Transaction Detail exports | draft-only: the AI never posts entries |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `trades-estimating` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Trades Estimating & Job Costing". Give it the `trades-estimating` skill, set the schedule (**On demand (quotes); daily invoice intake 6pm; monthly job-cost review**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: On demand (quotes); daily invoice intake 6pm; monthly job-cost review.

## Try it with the demo data
> Use the trades-estimating skill: estimate '6 outlets, 2 GFCI in kitchen, 40 ft run' in a 60-year-old house using 06-trades-estimating-job-costing/demo-data.

The demo business is fictional.

## Run it yourself (the routine)
1. Turn notes/photos into line items (`trades_estimate`). For photos, describe what you see and confirm counts with the contractor.
2. Price with the supplier list; show good/better/best and the code reminder list with its disclaimer.
3. For supplier quote text/PDFs, call `trades_extract_quote` and show lines needing review.
4. For invoices, call `trades_route_invoice`; flag low confidence or over budget.
5. Monthly: compare estimates vs actuals and update the labor ratio.

## What never happens automatically
- Every quote is reviewed and sent by the contractor
- Bills are approved before payment
- Code list is a reminder, not a compliance determination

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Customer names/addresses and pricing. Keep job folders in the contractor's Drive.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Hours from site visit to quote sent; win rate | | |
| Estimate vs actual hours variance; invoices mis-filed | | |

## Quality checks (evals)
```powershell
pytest 06-trades-estimating-job-costing -v
```

## Limits
Labor estimates need past jobs; start with the contractor's own rates. Always verify code requirements locally.

## 60-minute workshop outline
1. 10 min: time your last quote
2. 15 min: load price list + rates
3. 20 min: quote a real job live
4. 10 min: file this week's invoices
5. 5 min: pick win-rate goal

## Tools this workflow uses
`trades_estimate`, `trades_extract_quote`, `trades_route_invoice`, `trades_win_rate`
