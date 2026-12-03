# Collections & Cash Flow

**Get paid faster without awkward calls: ranked overdue list, polite reminders you approve, pay-now links.**

| | |
|---|---|
| Who it's for | Service firms, contractors, wholesalers and caterers who invoice customers on terms. |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Weekdays 8am; on payment received (event) |
| Connects to | QuickBooks/Xero/Square/Stripe invoices, Gmail, SMS via your existing provider |
| Main result to measure | Days sales outstanding (DSO); $ over 30 days late |

## The problem, in the owner's words
"I'm owed $18,000 and I hate chasing people. By the time I call, it's 60 days late."

## What you get
Every weekday: overdue invoices ranked by risk, the next reminder drafted for each (email -> text -> phone script), each with a pay-now link. You tap approve; payments close invoices and stop reminders automatically.

## What you need before you start
- Open invoices (QuickBooks/Xero/Square/Stripe or a Sheet)
- Customer contact info and whether they agreed to texts
- Payment link provider (Stripe, Square or QuickBooks Payments)

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| QuickBooks Online | the **Intuit QuickBooks** plugin (ChatGPT) or **QuickBooks** connector (Claude) | P&L, A/R Aging Detail, Transaction Detail exports | draft-only: the AI never posts entries |
| Square | Square's remote MCP server `https://mcp.squareup.com/mcp` (sign in with Square) | Transactions, Item Sales and Payouts exports | read scopes only; anything that changes Square needs approval |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `collections-cash-flow` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Collections & Cash Flow". Give it the `collections-cash-flow` skill, set the schedule (**Weekdays 8am; on payment received (event)**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Weekdays 8am; on payment received (event).

## Try it with the demo data
> Use the collections-cash-flow skill on the invoices in 03-collections-cash-flow/demo-data and queue today's reminders for my approval.

The demo business is fictional.

## Run it yourself (the routine)
1. Load open invoices and each customer's payment history.
2. Call `collections_risk` per invoice; sort highest risk and largest $ first.
3. For each invoice that is due for a step, call `collections_queue_reminder` (pass sms_consent from the customer record).
4. Show the approval list with tone, channel and pay link. Never send anything yourself.
5. Report DSO by customer and anyone who should be on deposit-required terms.

## What never happens automatically
- Every reminder waits for owner approval
- Texts only go to customers with recorded SMS consent - otherwise email
- Payment plans and write-offs are always the owner's call

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Customer names, emails, phone numbers and invoice amounts. Store consent records. No card or bank numbers are handled - payment links come from the processor.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Days sales outstanding (DSO); $ over 30 days late | | |
| Owner minutes per week spent chasing | | |

## Quality checks (evals)
```powershell
pytest 03-collections-cash-flow -v
```

## Limits
Risk score starts generic; it gets sharper after ~3 months of payment history.

## 60-minute workshop outline
1. 10 min: aging report today
2. 15 min: write your reminder tone together
3. 20 min: queue + approve first batch
4. 10 min: turn on pay links
5. 5 min: pick DSO target

## Tools this workflow uses
`collections_risk`, `collections_queue_reminder`, `list_pending_approvals`, `decide_approval`, `collections_dso`
