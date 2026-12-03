# Bathhouse & Spa Yield and Gift-Card Manager (Hot Springs)

**Price treatments to demand, fill the winter lull with locals packages and keep gift-card liability straight.**

> **Built for Hot Springs, AR.** Uses the shared Hot Springs demand calendar: Oaklawn race days and stakes (2026–27 meet), lake season, the Jan–Feb lull, holidays and your own local-events list.

| | |
|---|---|
| Who it's for | Bathhouses, day spas and massage studios - Hot Springs' signature product. |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Weekly, Wednesday |
| Connects to | Square Appointments/Payments/Gift Cards, QuickBooks |
| Main result to measure | Revenue per available treatment-room hour |

## The problem, in the owner's words
"We're turning people away on race Saturdays and empty on Tuesdays in February."

## What you get
Daily treatment prices capped +/-15% from the demand calendar, locals-package days, revenue per treatment-room hour, therapist session caps and gift-card liability.

## How this goes beyond today's tools
**What's out there now:** Booking systems (Square Appointments, Mindbody) offer reminders and basic reports.

**What this adds:** Hotel-style yield management for treatment rooms using the shared Hot Springs calendar, with therapist session caps and gift-card liability tied to QuickBooks deferred revenue.

## Compliance notes
Display massage-therapy licenses; no health claims in marketing. These are pointers, not legal advice.

## What you need before you start
- Service menu and base prices
- Bookings and revenue (Square)
- Gift cards sold/redeemed

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| Square | Square's remote MCP server `https://mcp.squareup.com/mcp` (sign in with Square) | Transactions, Item Sales and Payouts exports | read scopes only; anything that changes Square needs approval |
| QuickBooks Online | the **Intuit QuickBooks** plugin (ChatGPT) or **QuickBooks** connector (Claude) | P&L, A/R Aging Detail, Transaction Detail exports | draft-only: the AI never posts entries |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `hs-spa-bathhouse-yield` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Bathhouse & Spa Yield and Gift-Card Manager (Hot Springs)". Give it the `hs-spa-bathhouse-yield` skill, set the schedule (**Weekly, Wednesday**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Weekly, Wednesday.

## Try it with the demo data
> Use the hs-spa-bathhouse-yield skill on 24-hs-spa-bathhouse-yield/demo-data.

The demo business is fictional.

## Run it yourself (the routine)
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_spa_yield` for the next 30 days.
3. Draft a locals package for low-index days.
4. Call `hs_spa_gift_cards` monthly.

## What never happens automatically
- Price changes and packages approved by the owner

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Booking aggregates; no client health info.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Revenue per available treatment-room hour | | |
| Gift-card redemption rate | | |

## Quality checks (evals)
```powershell
pytest 24-hs-spa-bathhouse-yield -v
```

## Limits
Keep prices within your posted policy.

## 60-minute workshop outline
1. 10 min: what this costs you today (baseline number)
2. 15 min: connect QuickBooks/Square/Shopify or drop in exports
3. 20 min: run it live on your own data
4. 10 min: set the schedule and approval rules
5. 5 min: pick the number we compare in 4 weeks

## Tools this workflow uses
`hs_demand_calendar`, `hs_spa_yield`, `hs_spa_gift_cards`
