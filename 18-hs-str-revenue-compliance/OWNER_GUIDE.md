# Short-Term Rental Revenue & Compliance Copilot (Hot Springs)

**Catch underpriced race weekends, fill orphan nights, close owner statements and never miss the city license.**

> **Built for Hot Springs, AR.** Uses the shared Hot Springs demand calendar: Oaklawn race days and stakes (2026–27 meet), lake season, the Jan–Feb lull, holidays and your own local-events list.

| | |
|---|---|
| Who it's for | STR hosts and small vacation-rental managers (about 1,500-2,400 Hot Springs listings, depending on the data source). |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Weekly, Tuesday 8am; monthly owner statements |
| Connects to | Guesty/Hostaway/OwnerRez export, QuickBooks, comps CSV |
| Main result to measure | RevPAR vs comp set |

## The problem, in the owner's words
"I found out Derby weekend was booked at my normal rate. And my license renewal snuck up on me."

## What you get
Tuesday: a pricing gap report on unbooked nights vs comps; monthly: owner statements tied to bank deposits; always: license renewal and listing-copy checks.

## How this goes beyond today's tools
**What's out there now:** Guesty/Hostaway offer AI guest replies, dynamic pricing and review drafting.

**What this adds:** Audits your PMS instead of replacing it: event-aware gap report from the Hot Springs calendar, owner statements reconciled to QuickBooks deposits, the city's capped STR license tracked, and Fair Housing lint on listing copy.

## Compliance notes
Fair Housing Act (listing language); Hot Springs STR license cap and fees; lodging taxes. These are pointers, not legal advice.

## What you need before you start
- Nightly rates and bookings (PMS export)
- Comp median rates (AirDNA/AirROI CSV or manual)
- PMS payouts + bank deposits
- License expiration date and max occupancy

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| QuickBooks Online | the **Intuit QuickBooks** plugin (ChatGPT) or **QuickBooks** connector (Claude) | P&L, A/R Aging Detail, Transaction Detail exports | draft-only: the AI never posts entries |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `hs-str-revenue-compliance` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Short-Term Rental Revenue & Compliance Copilot (Hot Springs)". Give it the `hs-str-revenue-compliance` skill, set the schedule (**Weekly, Tuesday 8am; monthly owner statements**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Weekly, Tuesday 8am; monthly owner statements.

## Try it with the demo data
> Use the hs-str-revenue-compliance skill on 18-hs-str-revenue-compliance/demo-data and tell me what to fix.

The demo business is fictional.

## Run it yourself (the routine)
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_str_pricing_gaps` with rates, comps and booked nights.
3. Monthly: `hs_str_owner_statement` with payouts and deposits.
4. Call `hs_str_compliance` with the license date and listing text; fix any Fair Housing flags.

## What never happens automatically
- Rate changes are made by the host in the PMS
- Owner statements are reviewed before sending

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Booking data; no guest IDs or payment numbers.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| RevPAR vs comp set | | |
| Days to close owner statements | | |

## Quality checks (evals)
```powershell
pytest 18-hs-str-revenue-compliance -v
```

## Limits
Comp data varies by provider; pick one source and stick with it. License rules: verify the current city ordinance.

## 60-minute workshop outline
1. 10 min: what this costs you today (baseline number)
2. 15 min: connect QuickBooks/Square/Shopify or drop in exports
3. 20 min: run it live on your own data
4. 10 min: set the schedule and approval rules
5. 5 min: pick the number we compare in 4 weeks

## Tools this workflow uses
`hs_demand_calendar`, `hs_str_pricing_gaps`, `hs_str_owner_statement`, `hs_str_compliance`, `compliance_lint`
