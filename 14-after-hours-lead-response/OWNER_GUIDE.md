# After-Hours Lead Response

**Every inquiry gets a fast, helpful reply - even at 10pm - using answers you approved.**

| | |
|---|---|
| **Who it's for** | HVAC, plumbing, electrical, auto repair, med-spas and any business taking web/phone inquiries. |
| **Time to set up** | about 5 minutes with demo data · 15–30 minutes on your own data |
| **Runs on** | ChatGPT Business (plugin + Workspace Agent) or Claude (plugin / connector) |
| **Reads from** | none (email, documents or a Sheet) |
| **Schedule** | On new inquiry (event); morning summary 7am |
| **Main result** | Minutes to first reply; lead-to-booking % |

**Contents:** [Problem](#the-problem) · [Quick start](#5-minute-quick-start-demo-data) · [Checklist](#before-you-start-checklist) · [Data](#step-1-get-your-data-in-pick-one-route-per-system) · [Install](#step-2-install-the-plugin) · [Schedule](#step-3-put-it-on-a-schedule) · [First run](#step-4-first-run-on-your-data) · [Routine](#weekly-routine) · [Approvals](#what-never-happens-automatically) · [Prompts](#prompts-you-can-copy) · [Inputs](#input-format) · [Measure](#measure-the-result-pilot) · [Troubleshooting](#troubleshooting) · [Tools](#tool-reference)

## The problem
"People fill out my website form at night and by morning they've called someone else."

## What you get
Inquiries classified (emergency, booking, quote, complaint, general); instant replies from your approved templates with open slots; complaints and quotes routed to you.

## 5-minute quick start (demo data)
Try it on the fictional demo business first, so you know the setup works before touching real accounts.

1. **Install once** (PowerShell):
   ```powershell
   git clone https://github.com/ekul-the-hound/openworks_portfolio D:\openworks
   cd D:\openworks
   powershell -ExecutionPolicy Bypass -File .\setup.ps1
   ```
2. **Check this workflow** passes its tests:
   ```powershell
   .\.venv\Scripts\Activate.ps1
   pytest 14-after-hours-lead-response -v
   ```
3. **Connect the server to your AI app** (pick one):
   - *Claude Desktop:* add the `openworks` block from the main README to `%APPDATA%\Claude\claude_desktop_config.json`, then restart Claude.
   - *ChatGPT desktop app:* open the `D:\openworks` folder in the app (it reads `.agents/plugins/marketplace.json`) and enable **openworks-workflow-kit**.
   - *ChatGPT on the web:* see [docs/REMOTE_SERVER_AND_LOGIN.md](../docs/REMOTE_SERVER_AND_LOGIN.md).
4. **Paste this prompt:**
   > Use the lead-response skill on 14-after-hours-lead-response/demo-data and draft replies.

   You should get a one-sentence answer, a table of numbers, and any items waiting for approval. Nothing is sent anywhere.

## Before you start (checklist)
- [ ] Owner is present and can sign in to their own accounts
- [ ] ChatGPT **Business** workspace (OpenWorks businesses get 3 months free) or Claude Pro/Team/Enterprise
- [ ] Python 3.10+ installed (only for the local server; not needed with a hosted server)
- [ ] Your FAQ, service area and pricing ranges
- [ ] Approved reply templates
- [ ] Calendar with open slots
- [ ] `connections.example.json` copied to `%USERPROFILE%\openworks-data\connections.json`
- [ ] Before/after numbers written down (see [Measure the result](#measure-the-result-pilot))

## Step 1: Get your data in
This workflow doesn't need accounting or POS access. The inputs below come from email, documents or a Google Sheet. Connect Gmail/Outlook and Google Drive/SharePoint in ChatGPT or Claude (**Connectors**) so the AI can read them, or paste them in.

## Step 2: Install the plugin
**ChatGPT (Business)**
1. An admin turns on developer mode: **Workspace settings → Permissions & roles → Developer mode / custom MCP**.
2. You: **Settings → Apps → Advanced settings → Developer mode ON**.
3. Desktop: open `D:\openworks` in the ChatGPT desktop app and enable **openworks-workflow-kit** when prompted. Web: **Plugins → + → Add custom MCP server** with your hosted URL ([login guide](../docs/REMOTE_SERVER_AND_LOGIN.md)).
4. Start a new chat, then **+** → turn on **openworks-workflow-kit**. Type *"use the lead-response skill"* to confirm it loads.

**Claude**
1. Claude Code: `/plugin marketplace add D:\openworks` then `/plugin install openworks-workflow-kit@openworks`.
2. Claude Desktop: add the MCP block from the main README and upload `skills/lead-response/SKILL.md` under **Settings → Capabilities → Skills**.
3. Remote: **Settings → Connectors → Add custom connector** with your hosted URL.

## Step 3: Put it on a schedule
**ChatGPT:** **Agents → New workspace agent**
- **Name:** After-Hours Lead Response
- **Schedule:** On new inquiry (event); morning summary 7am
- **Tools:** openworks-workflow-kit + the connectors from Step 1
- **Approvals:** require approval for every send, post, payment or change
- **Instructions** (paste):
  ```
  You run the "After-Hours Lead Response" workflow for this business on schedule (On new inquiry (event); morning summary 7am). Use the lead-response skill and the OpenWorks tools for every number. Get data from none (email, documents or a Sheet) using connections_status to pick the route. Produce: a one-sentence summary, a table of key numbers, and the items waiting for approval. Never send, post, pay or change anything yourself. Queue it for the owner's approval. If data is missing or thin, say exactly what's missing.
  ```

**Claude:** create a **scheduled task** with the same timing and paste the same instructions.

## Step 4: First run on your data
1. Run it by hand once: *"Run the After-Hours Lead Response for this week using my real data."*
2. Compare 2–3 numbers against something the owner already trusts (a bank statement, the POS report).
3. Fix any column or date-range mismatches (see [Input format](#input-format)).
4. Approve or reject the queued items together, so the owner sees how approvals work.

## Weekly routine
1. Classify each inquiry with `leads_classify_and_draft`.
2. Emergency: reply with the emergency line and next slot.
3. Booking/general: reply from template; auto-send only if the template is marked auto-OK.
4. Quote/complaint: draft for owner, do not send.
5. Morning summary: leads, replies, bookings.

Typical time: **10–20 minutes** of owner review per run.

## What never happens automatically
- Only owner-approved templates are ever sent automatically
- Complaints and quotes always go to the owner
- SMS only with consent
- Messages, posts, payments and changes to your systems are only **queued**. The owner approves each one (`list_pending_approvals` → `decide_approval`), and every decision goes in the audit log.
- No passwords, API keys, card or bank numbers are ever typed into the chat.

## Prompts you can copy
- *"Run the After-Hours Lead Response for this week."*
- *"Show only what needs my approval."*
- *"Compare this week to last week and explain the biggest change in one sentence."*
- *"Which inputs are missing or look wrong?"*
- *"Start a pilot for this workflow with metrics "Minutes to first reply; lead-to-booking %", "After-hours leads captured (about 40% of inquiries arrive after hours per Podium)"."*

## Input format
These are the fields the tools expect. The demo file `demo-data/demo.json` has a full example. CSV exports are mapped to these fields automatically or by the AI.

| Field | What it is | Example (demo data) |
|---|---|---|
| `templates` | map of name → value | `{"emergency": "Hi {name}, we got your message. For emergencies call our 24/7 line at (5…` |
| `slots` | list | `["Tue 8am", "Tue 1pm", "Wed 9am"]` |
| `inquiries` | list of records with fields: `name`, `at`, `message` | `[{"name": "Kim", "at": "2026-12-01T22:14:00", "message": "Our furnace stopped, no heat …` |

## Your data
Customer name, contact and message. Keep in the business inbox/CRM.

## Measure the result (pilot)
Write down the "before" numbers on day one and measure the same way afterward. Full method: [pilot/PILOT_PLAN.md](../pilot/PILOT_PLAN.md).

| Measure | Before | After | How measured (same both times) |
|---|---|---|---|
| Minutes to first reply; lead-to-booking % | | | |
| After-hours leads captured (about 40% of inquiries arrive after hours per Podium) | | | |

In chat: *"Start a pilot for [business] using workflow \"After-Hours Lead Response\" with metrics "Minutes to first reply; lead-to-booking %", "After-hours leads captured (about 40% of inquiries arrive after hours per Podium)"."* Then record "baseline" now and "after" later. *"Show the pilot report"* gives you a before/after table you can share once the owner signs [the consent form](../pilot/CONSENT_FORM.md).

## Troubleshooting
| Problem | Fix |
|---|---|
| The skill doesn't show up in ChatGPT | Make sure the plugin is installed and enabled for this chat (**+** → plugins), and that you're in a Business workspace. Start a new chat after installing. |
| "Missing environment variables …" | Live connector keys aren't set. Add them to `%USERPROFILE%\openworks-data\.env` and restart the server, or use CSV exports instead. |
| The AI does the math itself instead of calling the tools | Say: *"Use the OpenWorks tools for every number."* The skill already asks for this. Usually the server isn't connected; check with *"run connections_status"*. |
| Numbers look wrong | Check the export's date range and that columns match the input table above. Run the demo first to confirm the setup works. |
| Something was sent that shouldn't have been | Nothing in the kit sends anything. Check whether another app or automation did it. Approvals and their history are listed with *"list pending approvals"* and in the audit log. |
| ChatGPT says the server needs login | You're using the web/remote server. Follow [docs/REMOTE_SERVER_AND_LOGIN.md](../docs/REMOTE_SERVER_AND_LOGIN.md). |

## Limits
Never quote prices beyond the approved ranges.

## 60-minute workshop outline (teach the owner to run it alone)
1. 10 min: count last week's missed leads
2. 20 min: write templates
3. 20 min: test with fake inquiries
4. 10 min: turn on

## Tool reference
| Tool | What it does | Inputs |
|---|---|---|
| `leads_classify_and_draft` | Classify an inquiry and draft a reply from owner-approved templates. | `message` (string), `name` (string), `templates` (object), `open_slots` (array) |

Shared tools available in every workflow: `connections_status`, `live_status`, `live_pull`, `list_pending_approvals`, `decide_approval`, `pilot_start`, `pilot_measure`, `pilot_report`.
