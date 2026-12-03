# Content Studio & Local SEO

**A week of posts in your voice, Google Business updates and review replies - you just swipe approve.**

| | |
|---|---|
| Who it's for | Restaurants, shops, salons and service businesses that rely on local customers. |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Weekly plan Thursday 3pm; review check daily |
| Connects to | Instagram/Facebook, Google Business Profile, Canva, Shopify/Square inventory |
| Main result to measure | Calls, direction requests and bookings from Google Business Profile |

## The problem, in the owner's words
"I know I should post and answer reviews. I just never have time, and when I do it sounds like a robot."

## What you get
A weekly post plan driven by what's overstocked, local events and weather; captions sized per platform; a Google Business Profile post; drafted review replies (complaints go to you).

## What you need before you start
- 10-20 past posts (to learn your voice)
- Inventory or specials list
- Google Business Profile access

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| Square | Square's remote MCP server `https://mcp.squareup.com/mcp` (sign in with Square) | Transactions, Item Sales and Payouts exports | read scopes only; anything that changes Square needs approval |
| Shopify | the **Shopify** plugin (ChatGPT) or connector (Claude); approve the access level in Shopify admin | Orders, Products and Inventory exports | read scopes only; never hand-make API tokens for AI tools |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `content-studio` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Content Studio & Local SEO". Give it the `content-studio` skill, set the schedule (**Weekly plan Thursday 3pm; review check daily**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Weekly plan Thursday 3pm; review check daily.

## Try it with the demo data
> Use the content-studio skill with 05-content-studio-local-seo/demo-data to plan next week's posts.

The demo business is fictional.

## Run it yourself (the routine)
1. Call `content_voice_profile` on past posts and keep the profile.
2. Call `content_ideas` with inventory, events and weather.
3. Draft captions in the owner's voice; call `content_queue_post` per post (they wait for approval).
4. Draft one `content_gbp_post` per week.
5. For new reviews, call `content_review_reply`; escalate low ratings.

## What never happens automatically
- Every post is approved before it's scheduled
- 1-2 star reviews are never answered automatically
- No offers or prices the owner didn't provide

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Public posts and reviews. Reviewer names only as shown publicly.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Calls, direction requests and bookings from Google Business Profile | | |
| Review response rate and time; posts per week | | |

## Quality checks (evals)
```powershell
pytest 05-content-studio-local-seo -v
```

## Limits
Image generation should use the owner's real photos where possible.

## 60-minute workshop outline
1. 10 min: look at your Google profile like a customer
2. 15 min: build your voice profile
3. 20 min: plan + approve next week
4. 10 min: answer 3 reviews together
5. 5 min: schedule

## Tools this workflow uses
`content_voice_profile`, `content_ideas`, `content_queue_post`, `content_gbp_post`, `content_review_reply`
