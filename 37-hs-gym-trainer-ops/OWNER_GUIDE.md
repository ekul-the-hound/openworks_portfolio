# Gym Owner & Personal Trainer Operations (Hot Springs)

**Renew packages before they run out, pay trainers right, keep clients showing up and progressing.**

> **Built for Hot Springs, AR.** Uses the shared Hot Springs demand calendar: Oaklawn race days and stakes (2026–27 meet), lake season, the Jan–Feb lull, holidays and your own local-events list.

| | |
|---|---|
| Who it's for | Gym owners with on-staff or independent trainers, and solo personal trainers (in-gym, studio or mobile). |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Weekly, Sunday 6pm (payroll + renewals); Monday client review |
| Connects to | Square or Mindbody, QuickBooks (payroll/deferred revenue), Trainerize/TrueCoach export |
| Main result to measure | Package renewal rate |

## The problem, in the owner's words
"Clients run out of sessions and just drift away, I spend Sunday night doing trainer payroll by hand, and I can't tell which ads turn into members."

## What you get
Weekly: renewal list (sessions running low or about to expire), trainer pay and utilization, clients whose attendance is slipping, next-session load suggestions from workout logs, and which lead sources actually become members.

## How this goes beyond today's tools
**What's out there now:** Trainer apps (Trainerize, TrueCoach, PT Distinction) handle programming and messaging; gym software (Mindbody, Glofox, Square) handles bookings and payments. They rarely talk to each other.

**What this adds:** Joins the money side (packages, payouts, prepaid-session liability in QuickBooks) with the coaching side (attendance, double-progression suggestions) and the sales side (lead -> trial -> member by source) in one weekly review, with a hard stop on progression when a client reports pain.

## Compliance notes
Not medical advice; independent-contractor vs employee rules for trainers (check with your CPA); TCPA consent for texts. These are pointers, not legal advice.

## What you need before you start
- Package sales (Square/Mindbody export): client, trainer, sessions bought/used, expiry, price
- Completed sessions by trainer
- Trainer pay terms (per session or % split) and available hours
- Attendance last 4 weeks per client
- Workout log for main lifts (optional)
- Leads with source and trial outcome

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| Square | Square's remote MCP server `https://mcp.squareup.com/mcp` (sign in with Square) | Transactions, Item Sales and Payouts exports | read scopes only; anything that changes Square needs approval |
| QuickBooks Online | the **Intuit QuickBooks** plugin (ChatGPT) or **QuickBooks** connector (Claude) | P&L, A/R Aging Detail, Transaction Detail exports | draft-only: the AI never posts entries |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `hs-gym-trainer-ops` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Gym Owner & Personal Trainer Operations (Hot Springs)". Give it the `hs-gym-trainer-ops` skill, set the schedule (**Weekly, Sunday 6pm (payroll + renewals); Monday client review**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Weekly, Sunday 6pm (payroll + renewals); Monday client review.

## Try it with the demo data
> Use the hs-gym-trainer-ops skill on 37-hs-gym-trainer-ops/demo-data and give me this week's review.

The demo business is fictional.

## Run it yourself (the routine)
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_trainer_packages`; list renewals and expiring sessions first, plus the prepaid-session liability.
3. Call `hs_trainer_payouts` for the pay period; show pay, gym share and utilization per trainer.
4. Call `hs_trainer_clients`; draft check-ins for slipping clients (only those who opted in to texts) and show load suggestions for each trainer to accept or change.
5. For membership churn across the whole gym, also run `hs_fitness_churn`.

## What never happens automatically
- Trainer payroll is approved by the owner before it's paid
- Load/program changes are the trainer's call
- Any pain or injury report stops progression and is referred to a doctor/PT
- Client messages only with consent

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Client names, attendance and workout numbers stay in your booking/training apps. No medical or health-condition details.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Package renewal rate | | |
| Trainer utilization % and lead-to-member % | | |

## Quality checks (evals)
```powershell
pytest 37-hs-gym-trainer-ops -v
```

## Limits
Progression suggestions use simple double-progression rules; they don't replace a trainer's judgment.

## 60-minute workshop outline
1. 10 min: what this costs you today (baseline number)
2. 15 min: connect QuickBooks/Square/Shopify or drop in exports
3. 20 min: run it live on your own data
4. 10 min: set the schedule and approval rules
5. 5 min: pick the number we compare in 4 weeks

## Tools this workflow uses
`hs_demand_calendar`, `hs_trainer_packages`, `hs_trainer_payouts`, `hs_trainer_clients`, `hs_fitness_churn`
