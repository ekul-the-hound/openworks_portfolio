# After-Hours Lead Response

**Every inquiry gets a fast, helpful reply - even at 10pm - using answers you approved.**

| | |
|---|---|
| Who it's for | HVAC, plumbing, electrical, auto repair, med-spas and any business taking web/phone inquiries. |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | On new inquiry (event); morning summary 7am |
| Connects to | Web form/Gmail, Google Calendar/Jobber/Housecall Pro, SMS via Zapier |
| Main result to measure | Minutes to first reply; lead-to-booking % |

## The problem, in the owner's words
"People fill out my website form at night and by morning they've called someone else."

## What you get
Inquiries classified (emergency, booking, quote, complaint, general); instant replies from your approved templates with open slots; complaints and quotes routed to you.

## What you need before you start
- Your FAQ, service area and pricing ranges
- Approved reply templates
- Calendar with open slots

## Connect your systems
This workflow doesn't need accounting or POS data. Its inputs come from email, documents or a Sheet (see *What you need*).

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `lead-response` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "After-Hours Lead Response". Give it the `lead-response` skill, set the schedule (**On new inquiry (event); morning summary 7am**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: On new inquiry (event); morning summary 7am.

## Try it with the demo data
> Use the lead-response skill on 14-after-hours-lead-response/demo-data and draft replies.

The demo business is fictional.

## Run it yourself (the routine)
1. Classify each inquiry with `leads_classify_and_draft`.
2. Emergency: reply with the emergency line and next slot.
3. Booking/general: reply from template; auto-send only if the template is marked auto-OK.
4. Quote/complaint: draft for owner, do not send.
5. Morning summary: leads, replies, bookings.

## What never happens automatically
- Only owner-approved templates are ever sent automatically
- Complaints and quotes always go to the owner
- SMS only with consent

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Customer name, contact and message. Keep in the business inbox/CRM.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Minutes to first reply; lead-to-booking % | | |
| After-hours leads captured (about 40% of inquiries arrive after hours per Podium) | | |

## Quality checks (evals)
```powershell
pytest 14-after-hours-lead-response -v
```

## Limits
Never quote prices beyond the approved ranges.

## 60-minute workshop outline
1. 10 min: count last week's missed leads
2. 20 min: write templates
3. 20 min: test with fake inquiries
4. 10 min: turn on

## Tools this workflow uses
`leads_classify_and_draft`
