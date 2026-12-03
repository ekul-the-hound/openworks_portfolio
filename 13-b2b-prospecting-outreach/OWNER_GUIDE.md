# B2B Prospecting & Outreach

**Find the right local buyers and send short emails that sound like you.**

| | |
|---|---|
| Who it's for | Food producers, farms, caterers, cleaners, printers and B2B service firms selling to local businesses. |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Weekly, Tuesday 10am |
| Connects to | Gmail, HubSpot or a Google Sheet CRM, web/maps research |
| Main result to measure | Reply rate (reference: 20% -> 75% reported by Ghost Grow 843) |

## The problem, in the owner's words
"I grow great microgreens but I don't know which chefs to call, and cold emails never get answered."

## What you get
A shortlist of 10 best-fit prospects with the reason they fit, and draft emails in your voice for you to approve. Tracks replies.

## What you need before you start
- Your ideal customer (types, distance, what they care about)
- A few emails you've written
- Your offer

## Connect your systems
This workflow doesn't need accounting or POS data. Its inputs come from email, documents or a Sheet (see *What you need*).

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `b2b-outreach` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "B2B Prospecting & Outreach". Give it the `b2b-outreach` skill, set the schedule (**Weekly, Tuesday 10am**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Weekly, Tuesday 10am.

## Try it with the demo data
> Use the b2b-outreach skill on 13-b2b-prospecting-outreach/demo-data: shortlist and draft 3 emails.

The demo business is fictional.

## Run it yourself (the routine)
1. Research local businesses that match the profile; record why each fits.
2. Call `prospect_shortlist`.
3. For the top prospects, call `prospect_outreach_brief` and write <=120-word emails in the owner's voice.
4. Queue for approval; log replies and report reply rate.

## What never happens automatically
- Every email is approved before it's sent
- No buying lists or scraping personal emails - business contacts only

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Business contact info from public sources. Honor unsubscribe requests (CAN-SPAM).

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Reply rate (reference: 20% -> 75% reported by Ghost Grow 843) | | |
| New accounts per month | | |

## Quality checks (evals)
```powershell
pytest 13-b2b-prospecting-outreach -v
```

## Limits
Results depend on the offer; the workflow improves targeting and speed, not product-market fit.

## 60-minute workshop outline
1. 10 min: describe your best customer
2. 20 min: build the prospect list
3. 20 min: write + approve 3 emails
4. 10 min: tracking

## Tools this workflow uses
`prospect_shortlist`, `prospect_outreach_brief`
