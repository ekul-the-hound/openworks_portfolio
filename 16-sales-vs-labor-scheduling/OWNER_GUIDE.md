# Sales-vs-Labor Scheduling

**A schedule that matches your busy hours - so you're not paying four people to stand around at 3pm.**

| | |
|---|---|
| Who it's for | Restaurants, cafes, retail stores and car washes with hourly staff. |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | Weekly, Thursday 2pm (before the schedule posts) |
| Connects to | POS (Square/Toast/Clover), 7shifts/Homebase/Gusto exports |
| Main result to measure | Labor % of sales |

## The problem, in the owner's words
"Labor is 34% of sales and I don't know which shifts to cut."

## What you get
Next week's recommended staffing by hour from your sales pattern, compared to your current schedule, with labor % and hours you could save.

## What you need before you start
- Hourly sales (POS)
- Current schedule (7shifts/Homebase/Sheet)
- Target sales per labor hour

## Connect your systems
Fill in `connections.json` (copy `connections.example.json` from the repo root; see [00-connect-your-systems](../00-connect-your-systems/OWNER_GUIDE.md)). The AI tries the official connector first, then this kit's adapter, then CSV exports.

| System | Best: official connector | Fallback: CSV export | Rule |
|---|---|---|---|
| Square | Square's remote MCP server `https://mcp.squareup.com/mcp` (sign in with Square) | Transactions, Item Sales and Payouts exports | read scopes only; anything that changes Square needs approval |

Using Toast, Clover, Xero or another system? Put its exports in the `csv` slot. The workflow reads the same columns.

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `labor-scheduling` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Sales-vs-Labor Scheduling". Give it the `labor-scheduling` skill, set the schedule (**Weekly, Thursday 2pm (before the schedule posts)**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: Weekly, Thursday 2pm (before the schedule posts).

## Try it with the demo data
> Use the labor-scheduling skill on 16-sales-vs-labor-scheduling/demo-data and show where I'm over- or under-staffed.

The demo business is fictional.

## Run it yourself (the routine)
1. Load last 4 weeks of hourly sales; average by hour for next week.
2. Call `labor_recommend` with sales per labor hour and minimum staff.
3. Show over/under-staffed hours and labor %. Manager decides.

## What never happens automatically
- Manager builds and posts the schedule; AI only recommends
- Follow local predictive-scheduling laws

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Read-only sales and labor data; employee names only if the manager includes them.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Labor % of sales | | |
| Payroll prep hours (reference: 4 hours saved per run reported) | | |

## Quality checks (evals)
```powershell
pytest 16-sales-vs-labor-scheduling -v
```

## Limits
Doesn't account for prep/cleaning roles unless added as fixed hours.

## 60-minute workshop outline
1. 10 min: labor % today
2. 20 min: export sales by hour
3. 20 min: compare to schedule
4. 10 min: pick 2 changes

## Tools this workflow uses
`labor_recommend`
