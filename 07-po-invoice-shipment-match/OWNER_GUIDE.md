# PO / Shipment / Invoice Match

**Catch vendor billing errors and chargebacks before you pay them.**

| | |
|---|---|
| Who it's for | Product makers selling to retailers, wholesalers, restaurants and manufacturers buying from many vendors. |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Daily 5pm, or on new invoice email |
| Connects to | Gmail/Outlook, Google Drive, QuickBooks/Xero, retailer portal exports |
| Main result to measure | $ errors caught/recovered per month |

## The problem, in the owner's words
"We got hit with chargebacks and paid invoices for things that never shipped. Nobody has time to check every line."

## What you get
Every invoice checked against its purchase order and what actually arrived. A mismatch table with dollar impact and a ready-to-send dispute letter per vendor.

## What you need before you start
- Purchase orders (Sheet/QuickBooks/email)
- Receiving or shipping records (packing slips, ASNs, BOLs)
- Vendor invoices (email/PDF)

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| QuickBooks Online | the **Intuit QuickBooks** plugin (ChatGPT) or **QuickBooks** connector (Claude) | P&L, A/R Aging Detail, Transaction Detail exports | draft-only: the AI never posts entries |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `po-invoice-match` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "PO / Shipment / Invoice Match". Give it the `po-invoice-match` skill, set the schedule (**Daily 5pm, or on new invoice email**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Daily 5pm, or on new invoice email.

## Try it with the demo data
> Use the po-invoice-match skill on 07-po-invoice-shipment-match/demo-data and draft any dispute letters.

The demo business is fictional.

## Run it yourself (the routine)
1. Extract PO, shipment and invoice lines (po, sku, qty, price).
2. Call `match_three_way`.
3. Group issues by vendor; total the impact.
4. Call `match_dispute_letter` per vendor and queue for approval.

## What never happens automatically
- Every dispute letter is approved before sending
- No invoice is paid or held automatically

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Vendor pricing and order data. No personal data.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| $ errors caught/recovered per month | | |
| Hours per week reconciling | | |

## Quality checks (evals)
```powershell
pytest 07-po-invoice-shipment-match -v
```

## Limits
Line items must share a PO number and SKU; messy SKUs need a mapping table first.

## 60-minute workshop outline
1. 10 min: find one past billing error
2. 20 min: set up PO/receiving/invoice exports
3. 20 min: run the match
4. 10 min: approve a dispute letter

## Tools this workflow uses
`match_three_way`, `match_dispute_letter`
