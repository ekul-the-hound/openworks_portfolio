# Daily Cash Reconciliation

**POS sales matched to bank deposits every day, across every location.**

| | |
|---|---|
| Who it's for | Restaurants, franchisees, retailers and salons - especially multi-location. |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Daily 9am |
| Connects to | POS exports (Square/Toast/Clover), bank CSV, QuickBooks |
| Main result to measure | Monthly reconciliation time (reference: 94% less time reported) |

## The problem, in the owner's words
"Reconciling three stores' cash every month takes me most of a week."

## What you get
Daily: each location's cash and card sales matched to deposits (allowing for card batch lag), with variances and missing deposits flagged for the manager.

## What you need before you start
- POS end-of-day reports per location
- Bank deposit export (CSV)

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| Square | Square's remote MCP server `https://mcp.squareup.com/mcp` (sign in with Square) | Transactions, Item Sales and Payouts exports | read scopes only; anything that changes Square needs approval |
| QuickBooks Online | the **Intuit QuickBooks** plugin (ChatGPT) or **QuickBooks** connector (Claude) | P&L, A/R Aging Detail, Transaction Detail exports | draft-only: the AI never posts entries |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `cash-reconciliation` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Daily Cash Reconciliation". Give it the `cash-reconciliation` skill, set the schedule (**Daily 9am**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Daily 9am.

## Try it with the demo data
> Use the cash-reconciliation skill on 11-cash-reconciliation/demo-data and show me any problems.

The demo business is fictional.

## Run it yourself (the routine)
1. Load POS daily totals and deposits.
2. Call `cashrec_reconcile` (tolerance $5, lag 3 days).
3. Show issues first: missing deposits, variances, unmatched deposits.
4. Summarize by location; ask manager for explanations.

## What never happens automatically
- Manager signs off on every variance explanation

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Read-only financial data (the Ted Taylor case gave ChatGPT read-only access to sales/labor data). No bank logins in the AI.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Monthly reconciliation time (reference: 94% less time reported) | | |
| Unexplained variance $ | | |

## Quality checks (evals)
```powershell
pytest 11-cash-reconciliation -v
```

## Limits
Tips paid out in cash and petty cash need their own lines to avoid false variances.

## 60-minute workshop outline
1. 10 min: how long does it take now?
2. 20 min: export POS + bank
3. 20 min: run and explain variances
4. 10 min: schedule

## Tools this workflow uses
`cashrec_reconcile`
