# Marina & Boat Rental Fleet Operations (Hot Springs)

**Price boats to demand, make the weather call early and keep engines on schedule.**

> **Built for Hot Springs, AR.** Uses the shared Hot Springs demand calendar: Oaklawn race days and stakes (2026–27 meet), lake season, the Jan–Feb lull, holidays and your own local-events list.

| | |
|---|---|
| Who it's for | Marinas, pontoon/boat rentals and fishing guides on Lake Hamilton and Lake Ouachita. |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Daily 6am in season |
| Connects to | Square, QuickBooks, weather forecast |
| Main result to measure | Revenue per boat-day |

## The problem, in the owner's words
"A storm rolls in and I spend the morning calling 15 renters one by one."

## What you get
Daily rental prices from the calendar, a go/watch/cancel weather call with drafted notices, maintenance due by engine hours and weather-refund checks.

## How this goes beyond today's tools
**What's out there now:** Booking tools take reservations; weather and pricing are manual.

**What this adds:** Combines lake-season demand, a wind/thunder rule and engine-hour maintenance into one morning check, with refunds reconciled between Square and QuickBooks.

## Compliance notes
Rental agreements; Corps of Engineers concession rules (verify). These are pointers, not legal advice.

## What you need before you start
- Fleet list with engine hours
- Base price
- Wind/thunder forecast
- Bookings and refunds

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| Square | Square's remote MCP server `https://mcp.squareup.com/mcp` (sign in with Square) | Transactions, Item Sales and Payouts exports | read scopes only; anything that changes Square needs approval |
| QuickBooks Online | the **Intuit QuickBooks** plugin (ChatGPT) or **QuickBooks** connector (Claude) | P&L, A/R Aging Detail, Transaction Detail exports | draft-only: the AI never posts entries |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `hs-marina-fleet` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Marina & Boat Rental Fleet Operations (Hot Springs)". Give it the `hs-marina-fleet` skill, set the schedule (**Daily 6am in season**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Daily 6am in season.

## Try it with the demo data
> Use the hs-marina-fleet skill on 32-hs-marina-fleet/demo-data.

The demo business is fictional.

## Run it yourself (the routine)
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_marina_ops` each morning.
3. If cancel: draft notices (approval required).

## What never happens automatically
- Cancellation notices and refunds approved by the owner

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Renter contact data stays in the booking system.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Revenue per boat-day | | |
| Weather-cancellation recovery % | | |

## Quality checks (evals)
```powershell
pytest 32-hs-marina-fleet -v
```

## Limits
Set your own wind/thunder limits.

## 60-minute workshop outline
1. 10 min: what this costs you today (baseline number)
2. 15 min: connect QuickBooks/Square/Shopify or drop in exports
3. 20 min: run it live on your own data
4. 10 min: set the schedule and approval rules
5. 5 min: pick the number we compare in 4 weeks

## Tools this workflow uses
`hs_demand_calendar`, `hs_marina_ops`
