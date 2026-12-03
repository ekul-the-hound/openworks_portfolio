# Gym & Studio Churn Early Warning (Hot Springs)

**Spot members who are about to quit and fix class times that don't fill.**

> **Built for Hot Springs, AR.** Uses the shared Hot Springs demand calendar: Oaklawn race days and stakes (2026–27 meet), lake season, the Jan–Feb lull, holidays and your own local-events list.

| | |
|---|---|
| Who it's for | Boutique fitness studios and gyms. |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Weekly, Monday |
| Connects to | Square, booking software export |
| Main result to measure | Monthly churn % |

## The problem, in the owner's words
"We lose people quietly. They just stop coming, then cancel in March."

## What you get
A weekly at-risk list (attendance drop, failed payments, new members) with consent flags, and class-fill actions.

## How this goes beyond today's tools
**What's out there now:** Membership software sends automated reminders.

**What this adds:** A simple, explainable churn score per member and class-schedule changes from fill rates, with outreach only to members who opted in.

## Compliance notes
TCPA for texts. These are pointers, not legal advice.

## What you need before you start
- Visits last 4 weeks vs prior 4
- Failed payments (Square)
- Class capacity and attendance

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| Square | Square's remote MCP server `https://mcp.squareup.com/mcp` (sign in with Square) | Transactions, Item Sales and Payouts exports | read scopes only; anything that changes Square needs approval |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `hs-fitness-churn` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Gym & Studio Churn Early Warning (Hot Springs)". Give it the `hs-fitness-churn` skill, set the schedule (**Weekly, Monday**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Weekly, Monday.

## Try it with the demo data
> Use the hs-fitness-churn skill on 36-hs-fitness-churn/demo-data.

The demo business is fictional.

## Run it yourself (the routine)
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_fitness_churn`.
3. Draft check-ins for at-risk members who can be texted; queue for approval.

## What never happens automatically
- Every message approved; consent enforced

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Member contact data stays in your system.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Monthly churn % | | |
| Class fill rate | | |

## Quality checks (evals)
```powershell
pytest 36-hs-fitness-churn -v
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
`hs_demand_calendar`, `hs_fitness_churn`
