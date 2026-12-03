# Contractor Job Costing & Change Orders (Hot Springs)

**Know which jobs are going over while you can still fix them, and bill every change.**

> **Built for Hot Springs, AR.** Uses the shared Hot Springs demand calendar: Oaklawn race days and stakes (2026–27 meet), lake season, the Jan–Feb lull, holidays and your own local-events list.

| | |
|---|---|
| Who it's for | Roofers, remodelers and general contractors. |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Weekly, Friday |
| Connects to | QuickBooks (projects), job folders |
| Main result to measure | Job margin vs estimate |

## The problem, in the owner's words
"We find out a kitchen lost money when the last bill comes in."

## What you get
Weekly job-cost variance by category, change-order drafts from site notes, lien-notice deadlines and storm-outreach lists (consent only).

## How this goes beyond today's tools
**What's out there now:** Construction software (Buildertrend, JobTread) tracks budgets; most small GCs live in QuickBooks + spreadsheets.

**What this adds:** Variance from QuickBooks bills by project against the estimate, change orders priced the same day, and lien deadlines tracked automatically.

## Compliance notes
Arkansas contractor licensing; lien law (verify). These are pointers, not legal advice.

## What you need before you start
- Estimate by category
- Actual costs by job (QuickBooks class/project)
- Last work dates

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| QuickBooks Online | the **Intuit QuickBooks** plugin (ChatGPT) or **QuickBooks** connector (Claude) | P&L, A/R Aging Detail, Transaction Detail exports | draft-only: the AI never posts entries |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `hs-contractor-job-control` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Contractor Job Costing & Change Orders (Hot Springs)". Give it the `hs-contractor-job-control` skill, set the schedule (**Weekly, Friday**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Weekly, Friday.

## Try it with the demo data
> Use the hs-contractor-job-control skill on 28-hs-contractor-job-control/demo-data.

The demo business is fictional.

## Run it yourself (the routine)
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_contractor_job_control`.
3. Draft change orders with `hs_contractor_change_order`.
4. Show lien deadlines under 14 days.

## What never happens automatically
- Change orders signed by the customer before work
- Lien notices reviewed by the owner/attorney

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Customer and job data.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Job margin vs estimate | | |
| Days to bill a change order | | |

## Quality checks (evals)
```powershell
pytest 28-hs-contractor-job-control -v
```

## Limits
Lien-notice windows vary - set notice_days with your attorney.

## 60-minute workshop outline
1. 10 min: what this costs you today (baseline number)
2. 15 min: connect QuickBooks/Square/Shopify or drop in exports
3. 20 min: run it live on your own data
4. 10 min: set the schedule and approval rules
5. 5 min: pick the number we compare in 4 weeks

## Tools this workflow uses
`hs_demand_calendar`, `hs_contractor_job_control`, `hs_contractor_change_order`, `trades_route_invoice`
