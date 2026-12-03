# Small Law Firm Trust & Deadlines (Hot Springs)

**Monthly IOLTA three-way reconciliation, a deadline calendar and a first-pass conflict check.**

> **Built for Hot Springs, AR.** Uses the shared Hot Springs demand calendar: Oaklawn race days and stakes (2026–27 meet), lake season, the Jan–Feb lull, holidays and your own local-events list.

| | |
|---|---|
| Who it's for | Small law firms. |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Monthly by the 10th; on new matter |
| Connects to | QuickBooks (trust account), calendar |
| Main result to measure | Reconciliation done by the 10th |

## The problem, in the owner's words
"Trust reconciliation is the thing I dread every month."

## What you get
Three-way reconciliation (bank, trust ledger, client ledgers) with negative-balance flags, deadline dates from a trigger date, and exact-name conflict hits.

## How this goes beyond today's tools
**What's out there now:** Practice-management suites (Clio) offer trust accounting at a monthly cost.

**What this adds:** Gives a QuickBooks-based small firm the three-way reconciliation and deadline math in minutes, with the attorney signing off.

## Compliance notes
Arkansas Rules of Professional Conduct (confidentiality, trust accounts). These are pointers, not legal advice.

## What you need before you start
- Bank balance
- Trust ledger balance
- Client ledger balances
- Trigger dates and rules

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| QuickBooks Online | the **Intuit QuickBooks** plugin (ChatGPT) or **QuickBooks** connector (Claude) | P&L, A/R Aging Detail, Transaction Detail exports | draft-only: the AI never posts entries |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `hs-law-firm-trust` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Small Law Firm Trust & Deadlines (Hot Springs)". Give it the `hs-law-firm-trust` skill, set the schedule (**Monthly by the 10th; on new matter**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Monthly by the 10th; on new matter.

## Try it with the demo data
> Use the hs-law-firm-trust skill on 34-hs-law-firm-trust/demo-data.

The demo business is fictional.

## Run it yourself (the routine)
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_law_trust_reconcile` monthly.
3. On new matters: `hs_law_conflicts` and `hs_law_deadlines`.

## What never happens automatically
- Attorney reviews every reconciliation and deadline
- No trust money moved by AI

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Client names only as needed; no privileged details without a firm data policy.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Reconciliation done by the 10th | | |
| Intake-to-engagement days | | |

## Quality checks (evals)
```powershell
pytest 34-hs-law-firm-trust -v
```

## Limits
Deadline rules must be verified against the applicable court rules.

## 60-minute workshop outline
1. 10 min: what this costs you today (baseline number)
2. 15 min: connect QuickBooks/Square/Shopify or drop in exports
3. 20 min: run it live on your own data
4. 10 min: set the schedule and approval rules
5. 5 min: pick the number we compare in 4 weeks

## Tools this workflow uses
`hs_demand_calendar`, `hs_law_trust_reconcile`, `hs_law_deadlines`, `hs_law_conflicts`
