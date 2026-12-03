# Medical Practice Access & Revenue Dashboard (PHI-free) (Hot Springs)

**Fill more of the schedule and shrink old A/R using de-identified numbers only.**

> **Built for Hot Springs, AR.** Uses the shared Hot Springs demand calendar: Oaklawn race days and stakes (2026–27 meet), lake season, the Jan–Feb lull, holidays and your own local-events list.

| | |
|---|---|
| Who it's for | Independent medical practices and clinics (health care is Garland County's largest employer). |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Weekly, Friday 3pm |
| Connects to | Practice-management summary exports, QuickBooks |
| Main result to measure | Days in A/R |

## The problem, in the owner's words
"Tuesdays have a 20% no-show rate and our 90-day A/R keeps growing, but nobody has time to dig."

## What you get
Fill % and no-show % by weekday, an overbooking suggestion, and A/R by payer bucket - from summary reports, never patient records.

## How this goes beyond today's tools
**What's out there now:** AI receptionists and eligibility tools from vendors who sign BAAs.

**What this adds:** Works where those don't: owner-level analytics that never touch PHI. A built-in guard refuses any field that isn't an allowed aggregate, so the workflow is safe to run on ChatGPT Business (which does not offer a BAA).

## Compliance notes
HIPAA: no PHI in ChatGPT Business. These are pointers, not legal advice.

## What you need before you start
- Schedule summary by weekday/provider (slots, booked, no-shows)
- A/R aging by payer bucket (PM report or QuickBooks)

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| QuickBooks Online | the **Intuit QuickBooks** plugin (ChatGPT) or **QuickBooks** connector (Claude) | P&L, A/R Aging Detail, Transaction Detail exports | draft-only: the AI never posts entries |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `hs-medical-practice` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Medical Practice Access & Revenue Dashboard (PHI-free) (Hot Springs)". Give it the `hs-medical-practice` skill, set the schedule (**Weekly, Friday 3pm**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Weekly, Friday 3pm.

## Try it with the demo data
> Use the hs-medical-practice skill on 21-hs-medical-practice/demo-data.

The demo business is fictional.

## Run it yourself (the routine)
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Check any pasted text with `compliance_lint` (kind=phi); refuse if anything identifying appears.
3. Call `hs_medical_access` with aggregates only.
4. Recommend overbooking, recall pushes and payer follow-ups as templates.

## What never happens automatically
- Never paste patient names, DOBs, MRNs or notes
- Patient-facing messages go through the practice's BAA-covered system

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
De-identified aggregates only. ChatGPT Business has no BAA (per OpenAI's Help Center - confirm before use).

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Days in A/R | | |
| % of schedule filled | | |

## Quality checks (evals)
```powershell
pytest 21-hs-medical-practice -v
```

## Limits
Aggregates only by design; patient-level work belongs in BAA-covered systems.

## 60-minute workshop outline
1. 10 min: what this costs you today (baseline number)
2. 15 min: connect QuickBooks/Square/Shopify or drop in exports
3. 20 min: run it live on your own data
4. 10 min: set the schedule and approval rules
5. 5 min: pick the number we compare in 4 weeks

## Tools this workflow uses
`hs_demand_calendar`, `hs_medical_access`, `compliance_lint`
