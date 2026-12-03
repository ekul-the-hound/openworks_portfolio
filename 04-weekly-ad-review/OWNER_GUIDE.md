# Weekly Ad Review

**A plain-English answer every Monday: is my ad money working, and should I move any of it?**

| | |
|---|---|
| Who it's for | Local businesses spending $300-$10,000/month on Meta, Google or TikTok ads. |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Weekly, Monday 7am |
| Connects to | Meta Ads, Google Ads, TikTok Ads (read), Square/Shopify sales |
| Main result to measure | Cost per sale / return on ad spend (from real sales) |

## The problem, in the owner's words
"I spend $1,200 a month on Facebook and Google and I honestly can't tell you if it works."

## What you get
Monday brief: what each campaign cost and returned (using real sales, not just platform claims), whether there's enough data to conclude anything, and at most a few capped budget moves for you to approve.

## What you need before you start
- Ad platform reports (Meta, Google Ads, TikTok - export or connector)
- Sales by week (Square/Shopify/QuickBooks)

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| Square | Square's remote MCP server `https://mcp.squareup.com/mcp` (sign in with Square) | Transactions, Item Sales and Payouts exports | read scopes only; anything that changes Square needs approval |
| Shopify | the **Shopify** plugin (ChatGPT) or connector (Claude); approve the access level in Shopify admin | Orders, Products and Inventory exports | read scopes only; never hand-make API tokens for AI tools |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `weekly-ad-review` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Weekly Ad Review". Give it the `weekly-ad-review` skill, set the schedule (**Weekly, Monday 7am**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Weekly, Monday 7am.

## Try it with the demo data
> Use the weekly-ad-review skill on 04-weekly-ad-review/demo-data and give me this week's brief.

The demo business is fictional.

## Run it yourself (the routine)
1. Pull last week's spend, clicks and conversions per campaign plus actual sales.
2. Call `ads_weekly_review` with campaigns, current spend and weekly budget.
3. If thin_data lists campaigns, say so plainly and keep their spend flat.
4. Write a 5-line brief: spend, sales, best/worst campaign, recommendation, what to test next.
5. For A/B tests, call `ads_sample_size` before starting and `ads_ab_test` before declaring a winner.

## What never happens automatically
- No budget changes without one-click owner approval
- Spend moves capped at +/-20% per week
- If data is thin, the answer is 'not enough data yet' - no moves

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Campaign metrics and aggregate sales. No customer-level data needed.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Cost per sale / return on ad spend (from real sales) | | |
| Owner time reviewing ads; wasted spend cut | | |

## Quality checks (evals)
```powershell
pytest 04-weekly-ad-review -v
```

## Limits
Most small accounts don't have enough conversions for strong conclusions - the workflow says so instead of guessing.

## 60-minute workshop outline
1. 10 min: what did you spend last month?
2. 15 min: connect ad + sales data
3. 20 min: read the first brief
4. 10 min: design one honest test
5. 5 min: schedule Mondays

## Tools this workflow uses
`ads_weekly_review`, `ads_ab_test`, `ads_sample_size`
