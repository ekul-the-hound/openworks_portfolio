# Accounting Firm Multi-Client Close Board (Hot Springs)

**See which clients are ready to close, which are blocked and what to ask each one for.**

> **Built for Hot Springs, AR.** Uses the shared Hot Springs demand calendar: Oaklawn race days and stakes (2026–27 meet), lake season, the Jan–Feb lull, holidays and your own local-events list.

| | |
|---|---|
| Who it's for | Accounting, tax and bookkeeping firms serving local small businesses. |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Weekly, Monday; daily in tax season |
| Connects to | QuickBooks Online Accountant |
| Main result to measure | Clients closed by day 10 |

## The problem, in the owner's words
"We chase 40 clients for the same documents every month."

## What you get
A readiness score per client (bank feed, uncategorized, W-9s, unreconciled accounts), drafted document requests and a tax-season capacity forecast.

## How this goes beyond today's tools
**What's out there now:** Firm practice tools (Karbon, TaxDome) manage tasks.

**What this adds:** Scores readiness from the QuickBooks data itself and drafts the exact ask - and lets the firm deliver the other workflows in this kit to its clients.

## Compliance notes
IRS Circular 230; taxpayer data safeguards. These are pointers, not legal advice.

## What you need before you start
- Per-client QuickBooks status (bank sync age, uncategorized, W-9s, unreconciled)

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| QuickBooks Online | the **Intuit QuickBooks** plugin (ChatGPT) or **QuickBooks** connector (Claude) | P&L, A/R Aging Detail, Transaction Detail exports | draft-only: the AI never posts entries |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `hs-cpa-close-board` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Accounting Firm Multi-Client Close Board (Hot Springs)". Give it the `hs-cpa-close-board` skill, set the schedule (**Weekly, Monday; daily in tax season**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Weekly, Monday; daily in tax season.

## Try it with the demo data
> Use the hs-cpa-close-board skill on 35-hs-cpa-close-board/demo-data.

The demo business is fictional.

## Run it yourself (the routine)
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_cpa_close_board`.
3. Queue document requests for staff approval.

## What never happens automatically
- Client emails approved by staff

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Client financial data stays in QuickBooks.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Clients closed by day 10 | | |
| Hours per close | | |

## Quality checks (evals)
```powershell
pytest 35-hs-cpa-close-board -v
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
`hs_demand_calendar`, `hs_cpa_close_board`, `books_close_packet`
