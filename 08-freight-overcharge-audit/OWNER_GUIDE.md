# Freight & Shipping Overcharge Audit

**Check every shipping charge against your contracted rates and file the refunds.**

| | |
|---|---|
| Who it's for | E-commerce shops, food producers and distributors shipping parcels or LTL freight. |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Weekly, Tuesday after invoices post |
| Connects to | Carrier billing exports, Shopify/ShipStation, Google Sheets |
| Main result to measure | $ refunded per quarter |

## The problem, in the owner's words
"UPS bills us $9,000 a month. I'm sure some of it is wrong but I can't check thousands of lines."

## What you get
Every carrier invoice compared to your rate card: overcharges, duplicate tracking numbers and missing contract rates, with a claims list and total recoverable.

## What you need before you start
- Carrier invoice CSV exports (UPS/FedEx/USPS/LTL)
- Your contracted rate card (or published rates)

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| Shopify | the **Shopify** plugin (ChatGPT) or connector (Claude); approve the access level in Shopify admin | Orders, Products and Inventory exports | read scopes only; never hand-make API tokens for AI tools |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `freight-audit` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Freight & Shipping Overcharge Audit". Give it the `freight-audit` skill, set the schedule (**Weekly, Tuesday after invoices post**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Weekly, Tuesday after invoices post.

## Try it with the demo data
> Use the freight-audit skill on 08-freight-overcharge-audit/demo-data and tell me how much we can claim back.

The demo business is fictional.

## Run it yourself (the routine)
1. Load carrier invoice lines and the rate card.
2. Call `freight_audit` (include residential fee if contracted).
3. Show overcharges and duplicates; total the recoverable amount.
4. Draft the claim submission for approval.

## What never happens automatically
- Claims list approved before submission

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Shipment and billing data; customer addresses only as included in carrier files.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| $ refunded per quarter | | |
| % of invoices audited (target 100%) | | |

## Quality checks (evals)
```powershell
pytest 08-freight-overcharge-audit -v
```

## Limits
Accessorial charges vary by contract; add them to the rate card for full coverage.

## 60-minute workshop outline
1. 10 min: pull last month's invoice
2. 20 min: build the rate card Sheet
3. 20 min: run the audit
4. 10 min: file claims

## Tools this workflow uses
`freight_audit`
