# Salon & Barber Chair Utilization (Hot Springs)

**Fill empty chairs with clients who are overdue - only the ones who said yes to texts.**

> **Built for Hot Springs, AR.** Uses the shared Hot Springs demand calendar: Oaklawn race days and stakes (2026–27 meet), lake season, the Jan–Feb lull, holidays and your own local-events list.

| | |
|---|---|
| Who it's for | Salons and barbershops, including booth-rent and solo stylists. |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Weekly, Monday; daily fill-in check |
| Connects to | Square Appointments, Square Payouts |
| Main result to measure | Chair utilization % |

## The problem, in the owner's words
"Thursday afternoons are dead and I've got 200 clients who haven't been back in 3 months."

## What you get
Median rebook interval, overdue clients, empty chair hours by stylist, and who can legally get a fill-in text right now.

## How this goes beyond today's tools
**What's out there now:** Booking apps send reminders and some offer AI receptionists.

**What this adds:** Predicts empty chair time per stylist and matches it to overdue clients with SMS consent inside quiet hours, plus a commission/booth-rent check against payouts.

## Compliance notes
TCPA prior express written consent for marketing texts. These are pointers, not legal advice.

## What you need before you start
- Visit history (Square Appointments)
- Stylist capacity and booked hours
- SMS consent list

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| Square | Square's remote MCP server `https://mcp.squareup.com/mcp` (sign in with Square) | Transactions, Item Sales and Payouts exports | read scopes only; anything that changes Square needs approval |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `hs-salon-chair-utilization` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Salon & Barber Chair Utilization (Hot Springs)". Give it the `hs-salon-chair-utilization` skill, set the schedule (**Weekly, Monday; daily fill-in check**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Weekly, Monday; daily fill-in check.

## Try it with the demo data
> Use the hs-salon-chair-utilization skill on 25-hs-salon-chair-utilization/demo-data.

The demo business is fictional.

## Run it yourself (the routine)
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_salon_rebook`.
3. Draft fill-in offers only for `text_offer_ok` clients; queue for approval.

## What never happens automatically
- Every text approved; consent + quiet hours enforced
- Honor STOP immediately

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Client names and phone numbers stay in the booking system.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Chair utilization % | | |
| 60-day rebook rate | | |

## Quality checks (evals)
```powershell
pytest 25-hs-salon-chair-utilization -v
```

## Limits
Needs 3+ months of visit history.

## 60-minute workshop outline
1. 10 min: what this costs you today (baseline number)
2. 15 min: connect QuickBooks/Square/Shopify or drop in exports
3. 20 min: run it live on your own data
4. 10 min: set the schedule and approval rules
5. 5 min: pick the number we compare in 4 weeks

## Tools this workflow uses
`hs_demand_calendar`, `hs_salon_rebook`
