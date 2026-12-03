# Senior Care Census & Staffing Planner (Hot Springs)

**Keep beds full, overtime down and know which referral sources actually produce move-ins.**

> **Built for Hot Springs, AR.** Uses the shared Hot Springs demand calendar: Oaklawn race days and stakes (2026–27 meet), lake season, the Jan–Feb lull, holidays and your own local-events list.

| | |
|---|---|
| Who it's for | Assisted living and in-home care providers (independent; screen out PE-owned). |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Weekly, Monday |
| Connects to | Payroll export, QuickBooks, CRM |
| Main result to measure | Occupancy % |

## The problem, in the owner's words
"Overtime is eating us alive and I don't know which hospital referrals turn into residents."

## What you get
Occupancy, caregiver overtime by person, a referral funnel by source and private-pay A/R.

## How this goes beyond today's tools
**What's out there now:** Care-management software handles charting.

**What this adds:** Business-side planning with no resident health data: referral source ROI, overtime before it happens, and occupancy trend.

## Compliance notes
HIPAA where applicable; Arkansas DHS licensing. These are pointers, not legal advice.

## What you need before you start
- Census counts
- Timesheets
- Inquiry/tour/move-in counts by source
- Private-pay aging (QuickBooks)

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| QuickBooks Online | the **Intuit QuickBooks** plugin (ChatGPT) or **QuickBooks** connector (Claude) | P&L, A/R Aging Detail, Transaction Detail exports | draft-only: the AI never posts entries |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `hs-senior-care-census` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Senior Care Census & Staffing Planner (Hot Springs)". Give it the `hs-senior-care-census` skill, set the schedule (**Weekly, Monday**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Weekly, Monday.

## Try it with the demo data
> Use the hs-senior-care-census skill on 33-hs-senior-care-census/demo-data.

The demo business is fictional.

## Run it yourself (the routine)
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_senior_census`.
3. Show overtime caregivers and the best referral source.

## What never happens automatically
- Family communications reviewed by staff

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
No resident health information.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Occupancy % | | |
| Overtime hours | | |

## Quality checks (evals)
```powershell
pytest 33-hs-senior-care-census -v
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
`hs_demand_calendar`, `hs_senior_census`
