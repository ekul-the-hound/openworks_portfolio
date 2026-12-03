# Inventory Dashboard & Reorder List

**Never run out of your bestsellers; stop buying what doesn't move.**

| | |
|---|---|
| Who it's for | Gift shops, boutiques, parts counters, bakeries and makers with 100-5,000 SKUs. |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Weekly, Wednesday 7am (before ordering day) |
| Connects to | Square, Shopify, Lightspeed, Google Sheets; Codex Sites for the dashboard |
| Main result to measure | Stockout days on top 20 items; inventory turns |

## The problem, in the owner's words
"We ran out of our top candle two weeks before Christmas and had boxes of stuff nobody wants."

## What you get
A reorder list sorted by days of stock left, with order quantities in case packs, a dead-stock list and inventory turns - plus a simple dashboard.

## What you need before you start
- POS item sales (Square, Shopify, Lightspeed or CSV)
- On-hand counts
- Vendor lead times and case sizes

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| Square | Square's remote MCP server `https://mcp.squareup.com/mcp` (sign in with Square) | Transactions, Item Sales and Payouts exports | read scopes only; anything that changes Square needs approval |
| Shopify | the **Shopify** plugin (ChatGPT) or connector (Claude); approve the access level in Shopify admin | Orders, Products and Inventory exports | read scopes only; never hand-make API tokens for AI tools |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `inventory-reorder` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Inventory Dashboard & Reorder List". Give it the `inventory-reorder` skill, set the schedule (**Weekly, Wednesday 7am (before ordering day)**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Weekly, Wednesday 7am (before ordering day).

## Try it with the demo data
> Use the inventory-reorder skill on 10-inventory-reorder/demo-data and give me this week's reorder list.

The demo business is fictional.

## Run it yourself (the routine)
1. Load daily sales (last 4-8 weeks), on-hand, lead time and case qty.
2. Call `inventory_reorder_list`.
3. List dead stock (no sale in 60+ days) with a markdown suggestion.
4. Build or refresh the dashboard; owner approves orders.

## What never happens automatically
- Owner approves the reorder list before any PO goes out

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Sales and stock data. No customer data.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Stockout days on top 20 items; inventory turns | | |
| Hours spent on ordering | | |

## Quality checks (evals)
```powershell
pytest 10-inventory-reorder -v
```

## Limits
Seasonal items need a seasonal history - flag new or holiday items for manual review.

## 60-minute workshop outline
1. 10 min: name your top 10 sellers
2. 20 min: export sales + counts
3. 20 min: run reorder list
4. 10 min: dashboard tour

## Tools this workflow uses
`inventory_reorder_list`
