# Bookkeeping & Month-End Close

**Categorized books, flagged problems and an accountant-ready close packet every month.**

| | |
|---|---|
| Who it's for | Owner-run businesses that do their own books in QuickBooks/Xero or hand a shoebox to an accountant. |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Weekly categorization Monday 7am; month-end close on business day 3 |
| Connects to | QuickBooks or Xero (read-only first), Gmail for receipts, Google Drive for the packet |
| Main result to measure | Hours to close the month; number of accountant follow-up questions |

## The problem, in the owner's words
"I spend two weekends a month in QuickBooks and still my accountant sends back questions."

## What you get
Weekly: transactions categorized with a confidence level; anything unsure goes to a short review list. Monthly: reconciliations, anomalies (duplicates, new subscriptions, price increases) and a one-page plain-English summary + close packet for the accountant.

## What you need before you start
- Bank/card transactions (QuickBooks or Xero connection, read-only to start; or CSV exports)
- Bank statement ending balances
- Receipts (photos or email) - optional

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| QuickBooks Online | the **Intuit QuickBooks** plugin (ChatGPT) or **QuickBooks** connector (Claude) | P&L, A/R Aging Detail, Transaction Detail exports | draft-only: the AI never posts entries |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `bookkeeping-close` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Bookkeeping & Month-End Close". Give it the `bookkeeping-close` skill, set the schedule (**Weekly categorization Monday 7am; month-end close on business day 3**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Weekly categorization Monday 7am; month-end close on business day 3.

## Try it with the demo data
> Use the bookkeeping-close skill on 02-bookkeeping-month-end-close/demo-data: categorize, list anomalies and write the monthly summary.

The demo business is fictional.

## Run it yourself (the routine)
1. Pull last period's transactions (read-only).
2. Call `books_categorize` for each; collect anything with needs_review=true into a review list.
3. Call `books_anomalies` and list duplicates, new subscriptions, price increases and unusually large bills.
4. Reconcile each account to the statement balance; list unmatched items.
5. Call `books_close_packet` and `books_monthly_summary`. Present: summary sentence, open items, review list.
6. Ask the owner to approve categories before anything is written back.

## What never happens automatically
- Nothing is posted to the ledger without owner approval
- Low-confidence categories (< 0.75) always go to review
- The tax figure is a planning worksheet for the CPA, never filed or paid by AI

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Financial data. Start read-only. No bank credentials are entered into ChatGPT/Claude - use the accounting app's own connector. Keep the packet in the owner's Drive.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Hours to close the month; number of accountant follow-up questions | | |
| % transactions auto-categorized correctly (eval) | | |

## Quality checks (evals)
```powershell
pytest 02-bookkeeping-month-end-close -v
```

## Limits
Categorization accuracy depends on history - expect more review items in month one. Tax estimate is simplified.

## 60-minute workshop outline
1. 10 min: how long close takes today (baseline)
2. 15 min: connect QuickBooks read-only
3. 20 min: categorize last month + review queue
4. 10 min: read the anomaly list together
5. 5 min: schedule it

## Tools this workflow uses
`books_categorize`, `books_anomalies`, `books_close_packet`, `books_cash_forecast`, `books_monthly_summary`, `books_cpa_worksheet`
