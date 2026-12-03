# Vendor Price Monitor

**Know the moment a supplier raises prices - and who's cheapest for what you buy.**

| | |
|---|---|
| Who it's for | Sign shops, restaurants, contractors and retailers buying the same items from several suppliers. |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Weekly, Monday 6am |
| Connects to | Supplier sites/PDFs (web research), Google Sheets, Square/Shopify inventory |
| Main result to measure | Hours/week on price checks (Sign Badgers: hours -> 15-20 min) |

## The problem, in the owner's words
"I used to spend hours every week checking supplier prices. Now I just don't check."

## What you get
A weekly price-change report (what went up, by how much), the cheapest vendor per item and the $ you'd save by switching.

## What you need before you start
- Supplier price sheets/catalog exports or website pages
- Your usual items and monthly quantities

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| QuickBooks Online | the **Intuit QuickBooks** plugin (ChatGPT) or **QuickBooks** connector (Claude) | P&L, A/R Aging Detail, Transaction Detail exports | draft-only: the AI never posts entries |
| Square | Square's remote MCP server `https://mcp.squareup.com/mcp` (sign in with Square) | Transactions, Item Sales and Payouts exports | read scopes only; anything that changes Square needs approval |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `vendor-price-monitor` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Vendor Price Monitor". Give it the `vendor-price-monitor` skill, set the schedule (**Weekly, Monday 6am**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Weekly, Monday 6am.

## Try it with the demo data
> Use the vendor-price-monitor skill on 09-vendor-price-monitor/demo-data: what changed and where should I buy?

The demo business is fictional.

## Run it yourself (the routine)
1. Collect this week's prices per (vendor, sku); keep last week's.
2. Call `vendors_price_changes` (3% threshold).
3. Call `vendors_best_vendor` with quantities; report savings.
4. Draft POs only when asked; owner approves.

## What never happens automatically
- Purchase orders are approved by the owner

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Supplier prices only.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Hours/week on price checks (Sign Badgers: hours -> 15-20 min) | | |
| $ saved per month | | |

## Quality checks (evals)
```powershell
pytest 09-vendor-price-monitor -v
```

## Limits
Website prices can be login-only; use catalog exports when available.

## 60-minute workshop outline
1. 10 min: list your top 20 items
2. 20 min: build the price Sheet
3. 20 min: run it
4. 10 min: schedule

## Tools this workflow uses
`vendors_price_changes`, `vendors_best_vendor`
