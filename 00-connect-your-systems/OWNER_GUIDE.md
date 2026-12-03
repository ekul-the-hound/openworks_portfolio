# Connect Your Systems (QuickBooks, Square, Shopify)

**Do this once per business. Every workflow then reads from the same connections.**

## Where the connections go

There are two places:

1. **Inside ChatGPT or Claude.** This is the official connector, and it's always the best choice.
2. **`connections.json`.** This file tells the kit which system you use, in what order to try connections, and where your CSV exports are. Copy `connections.example.json` from the repo root to a private folder and fill it in:

```powershell
mkdir $env:USERPROFILE\openworks-data
copy D:\openworks\connections.example.json $env:USERPROFILE\openworks-data\connections.json
setx OPENWORKS_DATA "$env:USERPROFILE\openworks-data"
```

> Never put passwords, API tokens, card numbers or bank account numbers in `connections.json`. Sign-ins happen inside the official connector.

## The three slots

| Slot in `connections.json` | System | 1st choice: official connector | 2nd: kit adapter / self-hosted | 3rd: CSV exports |
|---|---|---|---|---|
| `accounting` | **QuickBooks Online** | ChatGPT → Plugins → search "Intuit QuickBooks" → Connect (U.S. only). Claude → Connectors → QuickBooks. | Intuit's open-source `quickbooks-online-mcp-server` (needs your own Intuit developer app + OAuth) | P&L, A/R Aging Detail, Transaction Detail by Account |
| `pos_payments` | **Square** | Remote MCP `https://mcp.squareup.com/mcp`. Sign in with Square and grant read access. | `npx square-mcp-server start` (access token in an env var; beta) | Transactions, Item Sales, Payouts |
| `ecommerce` | **Shopify** | Shopify plugin (ChatGPT) / connector (Claude). Approve the access level in Shopify admin. | GraphQL Admin API app. Shopify advises against hand-made tokens for AI tools. | Orders, Products, Inventory |

Fill in the `<...>` placeholders you know (Square location ID, `your-store.myshopify.com`, QuickBooks realm ID). Leave the rest blank.

**Using a different system?** Toast, Clover, Xero, Jobber, Guesty, Dentrix and others all work through the `csv` slot: export the report and put the file path in `connections.json`. The `other_systems` block holds paths for property-management, field-service and dental summary exports.

## Recommended read-only permissions

| System | Ask for |
|---|---|
| Square | `MERCHANT_PROFILE_READ`, `PAYMENTS_READ`, `ORDERS_READ`, `ITEMS_READ`, `INVENTORY_READ`, `PAYOUTS_READ` (+ `TIMECARDS_READ` for scheduling, `CUSTOMERS_READ` for salons/fitness) |
| Shopify | `read_orders`, `read_products`, `read_inventory` (+ `read_customers`, `read_reports` if needed) |
| QuickBooks | Intuit's accounting permission covers both reading and writing, so the kit enforces **draft-only**: the AI never posts entries. |

Check these permission names against each vendor's current OAuth documentation before a live setup.

## Write rules (already set in the example file)

- `accounting.write_policy = "draft_only"`: the AI prepares entries and invoices, and you post them.
- `pos_payments.write_policy` and `ecommerce.write_policy` are `"approval_required"`: nothing changes in Square or Shopify without your approval.

## Check it

Ask ChatGPT or Claude: *"Use connect-business-systems and show my connections status."* That runs the `connections_status` tool, which lists what's configured and the order the AI will try each connection.

## Local events (Hot Springs workflows)

Copy `local-events.example.csv` to `local-events.csv` and add dates the built-in calendar doesn't know, using the columns `date,name,multiplier`. The built-in calendar already covers Oaklawn's 2026–27 meet and stakes, lake season, the Jan–Feb lull and major holidays. Other event dates in the example file are placeholders to verify.
