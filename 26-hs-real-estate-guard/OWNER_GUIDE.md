# Real Estate Deadlines & Fair Housing Guard (Hot Springs)

**Never miss a contract deadline, and catch risky listing language before it goes live.**

> **Built for Hot Springs, AR.** Uses the shared Hot Springs demand calendar: Oaklawn race days and stakes (2026–27 meet), lake season, the Jan–Feb lull, holidays and your own local-events list.

| | |
|---|---|
| Who it's for | Real estate brokerages, agents and property managers (lake and retirement market). |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Daily deadline check 7am; per listing |
| Connects to | MLS export, transaction software, QuickBooks (PM) |
| Main result to measure | Days on market vs area median |

## The problem, in the owner's words
"I wrote 'perfect for retirees' in a listing and my broker had a fit."

## What you get
Transaction deadline tracker, days-on-market vs the area median, Fair Housing lint on every listing, and rent-roll delinquency for managers.

## How this goes beyond today's tools
**What's out there now:** Listing-copy AI tools write descriptions; transaction software tracks dates.

**What this adds:** Puts compliance in front of the copy: every AI-written listing passes a Fair Housing lint, and deadlines and DOM-based price-review flags run from the same skill.

## Compliance notes
Fair Housing Act; Arkansas Real Estate Commission advertising rules. These are pointers, not legal advice.

## What you need before you start
- Contract dates and terms
- Your listings' DOM + area DOM
- Listing drafts
- Rent roll (managers)

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| QuickBooks Online | the **Intuit QuickBooks** plugin (ChatGPT) or **QuickBooks** connector (Claude) | P&L, A/R Aging Detail, Transaction Detail exports | draft-only: the AI never posts entries |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `hs-real-estate-guard` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Real Estate Deadlines & Fair Housing Guard (Hot Springs)". Give it the `hs-real-estate-guard` skill, set the schedule (**Daily deadline check 7am; per listing**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Daily deadline check 7am; per listing.

## Try it with the demo data
> Use the hs-real-estate-guard skill on 26-hs-real-estate-guard/demo-data.

The demo business is fictional.

## Run it yourself (the routine)
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_realestate_deadlines` daily.
3. Run every listing through `hs_realestate_listing_check` before publishing.
4. Flag listings with DOM > 1.5x median for a price conversation.

## What never happens automatically
- Listings published by the agent after review

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Client contact data stays in the CRM.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Days on market vs area median | | |
| Missed deadlines (target 0) | | |

## Quality checks (evals)
```powershell
pytest 26-hs-real-estate-guard -v
```

## Limits
Lint catches common phrases; the agent remains responsible.

## 60-minute workshop outline
1. 10 min: what this costs you today (baseline number)
2. 15 min: connect QuickBooks/Square/Shopify or drop in exports
3. 20 min: run it live on your own data
4. 10 min: set the schedule and approval rules
5. 5 min: pick the number we compare in 4 weeks

## Tools this workflow uses
`hs_demand_calendar`, `hs_realestate_deadlines`, `hs_realestate_listing_check`, `compliance_lint`
