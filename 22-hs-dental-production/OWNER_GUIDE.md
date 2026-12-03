# Dental Production & Recall Planner (PHI-free) (Hot Springs)

**Know by mid-month if you'll hit the production goal, and how many hygiene openings recall should fill.**

> **Built for Hot Springs, AR.** Uses the shared Hot Springs demand calendar: Oaklawn race days and stakes (2026–27 meet), lake season, the Jan–Feb lull, holidays and your own local-events list.

| | |
|---|---|
| Who it's for | Independent dental practices (screen out DSO/PE-owned practices for OpenWorks). |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Weekly, Monday 7am |
| Connects to | PMS summary CSV, QuickBooks |
| Main result to measure | Production per day vs goal |

## The problem, in the owner's words
"We find out we missed production on the 31st."

## What you get
Production pace vs goal with the daily amount needed, recall reappointment %, payer mix from deposits, and treatment-acceptance funnel.

## How this goes beyond today's tools
**What's out there now:** About 43% of dentists use AI for at least one task (ADA HPI 2026), mostly insurance verification and front-desk tools.

**What this adds:** Owner-level production planning from summary counts: projects month-end, sizes the recall gap in chair hours and tracks payer mix from QuickBooks deposits - all PHI-free.

## Compliance notes
HIPAA. These are pointers, not legal advice.

## What you need before you start
- Day sheet / production summary (Dentrix, Eaglesoft, Open Dental)
- Recall due vs scheduled counts
- Deposits by payer (QuickBooks)

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| QuickBooks Online | the **Intuit QuickBooks** plugin (ChatGPT) or **QuickBooks** connector (Claude) | P&L, A/R Aging Detail, Transaction Detail exports | draft-only: the AI never posts entries |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `hs-dental-production` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Dental Production & Recall Planner (PHI-free) (Hot Springs)". Give it the `hs-dental-production` skill, set the schedule (**Weekly, Monday 7am**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Weekly, Monday 7am.

## Try it with the demo data
> Use the hs-dental-production skill on 22-hs-dental-production/demo-data.

The demo business is fictional.

## Run it yourself (the routine)
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_dental_production`.
3. If not on track, show the daily amount needed and the recall openings to fill.

## What never happens automatically
- Patient outreach runs in the practice's BAA-covered system

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Counts and dollars only - no patient data.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Production per day vs goal | | |
| Recall reappointment rate | | |

## Quality checks (evals)
```powershell
pytest 22-hs-dental-production -v
```

## Limits
Aggregates only.

## 60-minute workshop outline
1. 10 min: what this costs you today (baseline number)
2. 15 min: connect QuickBooks/Square/Shopify or drop in exports
3. 20 min: run it live on your own data
4. 10 min: set the schedule and approval rules
5. 5 min: pick the number we compare in 4 weeks

## Tools this workflow uses
`hs_demand_calendar`, `hs_dental_production`, `compliance_lint`
