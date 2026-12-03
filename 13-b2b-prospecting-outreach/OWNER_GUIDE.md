# B2B Prospecting & Outreach

**Find the right local buyers and send short emails that sound like you.**

| | |
|---|---|
| **Who it's for** | Food producers, farms, caterers, cleaners, printers and B2B service firms selling to local businesses. |
| **Time to set up** | about 5 minutes with demo data · 15–30 minutes on your own data |
| **Runs on** | ChatGPT Business (plugin + Workspace Agent) or Claude (plugin / connector) |
| **Reads from** | none (email, documents or a Sheet) |
| **Schedule** | Weekly, Tuesday 10am |
| **Main result** | Reply rate (reference: 20% -> 75% reported by Ghost Grow 843) |

**Contents:** [Problem](#the-problem) · [Quick start](#5-minute-quick-start-demo-data) · [Checklist](#before-you-start-checklist) · [Data](#step-1-get-your-data-in-pick-one-route-per-system) · [Install](#step-2-install-the-plugin) · [Schedule](#step-3-put-it-on-a-schedule) · [First run](#step-4-first-run-on-your-data) · [Routine](#weekly-routine) · [Approvals](#what-never-happens-automatically) · [Prompts](#prompts-you-can-copy) · [Inputs](#input-format) · [Measure](#measure-the-result-pilot) · [Troubleshooting](#troubleshooting) · [Tools](#tool-reference)

## The problem
"I grow great microgreens but I don't know which chefs to call, and cold emails never get answered."

## What you get
A shortlist of 10 best-fit prospects with the reason they fit, and draft emails in your voice for you to approve. Tracks replies.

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
   pytest 13-b2b-prospecting-outreach -v
   ```
3. **Connect the server to your AI app** (pick one):
   - *Claude Desktop:* add the `openworks` block from the main README to `%APPDATA%\Claude\claude_desktop_config.json`, then restart Claude.
   - *ChatGPT desktop app:* open the `D:\openworks` folder in the app (it reads `.agents/plugins/marketplace.json`) and enable **openworks-workflow-kit**.
   - *ChatGPT on the web:* see [docs/REMOTE_SERVER_AND_LOGIN.md](../docs/REMOTE_SERVER_AND_LOGIN.md).
4. **Paste this prompt:**
   > Use the b2b-outreach skill on 13-b2b-prospecting-outreach/demo-data: shortlist and draft 3 emails.

   You should get a one-sentence answer, a table of numbers, and any items waiting for approval. Nothing is sent anywhere.

## Before you start (checklist)
- [ ] Owner is present and can sign in to their own accounts
- [ ] ChatGPT **Business** workspace (OpenWorks businesses get 3 months free) or Claude Pro/Team/Enterprise
- [ ] Python 3.10+ installed (only for the local server; not needed with a hosted server)
- [ ] Your ideal customer (types, distance, what they care about)
- [ ] A few emails you've written
- [ ] Your offer
- [ ] `connections.example.json` copied to `%USERPROFILE%\openworks-data\connections.json`
- [ ] Before/after numbers written down (see [Measure the result](#measure-the-result-pilot))

## Step 1: Get your data in
This workflow doesn't need accounting or POS access. The inputs below come from email, documents or a Google Sheet. Connect Gmail/Outlook and Google Drive/SharePoint in ChatGPT or Claude (**Connectors**) so the AI can read them, or paste them in.

## Step 2: Install the plugin
**ChatGPT (Business)**
1. An admin turns on developer mode: **Workspace settings → Permissions & roles → Developer mode / custom MCP**.
2. You: **Settings → Apps → Advanced settings → Developer mode ON**.
3. Desktop: open `D:\openworks` in the ChatGPT desktop app and enable **openworks-workflow-kit** when prompted. Web: **Plugins → + → Add custom MCP server** with your hosted URL ([login guide](../docs/REMOTE_SERVER_AND_LOGIN.md)).
4. Start a new chat, then **+** → turn on **openworks-workflow-kit**. Type *"use the b2b-outreach skill"* to confirm it loads.

**Claude**
1. Claude Code: `/plugin marketplace add D:\openworks` then `/plugin install openworks-workflow-kit@openworks`.
2. Claude Desktop: add the MCP block from the main README and upload `skills/b2b-outreach/SKILL.md` under **Settings → Capabilities → Skills**.
3. Remote: **Settings → Connectors → Add custom connector** with your hosted URL.

## Step 3: Put it on a schedule
**ChatGPT:** **Agents → New workspace agent**
- **Name:** B2B Prospecting & Outreach
- **Schedule:** Weekly, Tuesday 10am
- **Tools:** openworks-workflow-kit + the connectors from Step 1
- **Approvals:** require approval for every send, post, payment or change
- **Instructions** (paste):
  ```
  You run the "B2B Prospecting & Outreach" workflow for this business on schedule (Weekly, Tuesday 10am). Use the b2b-outreach skill and the OpenWorks tools for every number. Get data from none (email, documents or a Sheet) using connections_status to pick the route. Produce: a one-sentence summary, a table of key numbers, and the items waiting for approval. Never send, post, pay or change anything yourself. Queue it for the owner's approval. If data is missing or thin, say exactly what's missing.
  ```

**Claude:** create a **scheduled task** with the same timing and paste the same instructions.

## Step 4: First run on your data
1. Run it by hand once: *"Run the B2B Prospecting & Outreach for this week using my real data."*
2. Compare 2–3 numbers against something the owner already trusts (a bank statement, the POS report).
3. Fix any column or date-range mismatches (see [Input format](#input-format)).
4. Approve or reject the queued items together, so the owner sees how approvals work.

## Weekly routine
1. Research local businesses that match the profile; record why each fits.
2. Call `prospect_shortlist`.
3. For the top prospects, call `prospect_outreach_brief` and write <=120-word emails in the owner's voice.
4. Queue for approval; log replies and report reply rate.

Typical time: **10–20 minutes** of owner review per run.

## What never happens automatically
- Every email is approved before it's sent
- No buying lists or scraping personal emails - business contacts only
- Messages, posts, payments and changes to your systems are only **queued**. The owner approves each one (`list_pending_approvals` → `decide_approval`), and every decision goes in the audit log.
- No passwords, API keys, card or bank numbers are ever typed into the chat.

## Prompts you can copy
- *"Run the B2B Prospecting & Outreach for this week."*
- *"Show only what needs my approval."*
- *"Compare this week to last week and explain the biggest change in one sentence."*
- *"Which inputs are missing or look wrong?"*
- *"Start a pilot for this workflow with metrics "Reply rate (reference: 20% -> 75% reported by Ghost Grow 843)", "New accounts per month"."*

## Input format
These are the fields the tools expect. The demo file `demo-data/demo.json` has a full example. CSV exports are mapped to these fields automatically or by the AI.

| Field | What it is | Example (demo data) |
|---|---|---|
| `ideal` | map of name → value | `{"types": ["restaurant", "cafe"], "max_miles": 25, "keywords": ["farm-to-table", "seaso…` |
| `prospects` | list of records with fields: `name`, `type`, `miles`, `notes`, `contact_name` | `[{"name": "Hearth & Vine", "type": "restaurant", "miles": 8, "notes": "Farm-to-table, s…` |
| `voice` | map of name → value | `{"tone": "friendly, plain, short", "sign_off": "- Marcus, Ghostline Greens"}` |
| `offer` | text | `"free tasting box of 4 microgreen varieties"` |

## Your data
Business contact info from public sources. Honor unsubscribe requests (CAN-SPAM).

## Measure the result (pilot)
Write down the "before" numbers on day one and measure the same way afterward. Full method: [pilot/PILOT_PLAN.md](../pilot/PILOT_PLAN.md).

| Measure | Before | After | How measured (same both times) |
|---|---|---|---|
| Reply rate (reference: 20% -> 75% reported by Ghost Grow 843) | | | |
| New accounts per month | | | |

In chat: *"Start a pilot for [business] using workflow \"B2B Prospecting & Outreach\" with metrics "Reply rate (reference: 20% -> 75% reported by Ghost Grow 843)", "New accounts per month"."* Then record "baseline" now and "after" later. *"Show the pilot report"* gives you a before/after table you can share once the owner signs [the consent form](../pilot/CONSENT_FORM.md).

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
Results depend on the offer; the workflow improves targeting and speed, not product-market fit.

## 60-minute workshop outline (teach the owner to run it alone)
1. 10 min: describe your best customer
2. 20 min: build the prospect list
3. 20 min: write + approve 3 emails
4. 10 min: tracking

## Tool reference
| Tool | What it does | Inputs |
|---|---|---|
| `prospect_shortlist` | Rank prospects by fit to the ideal customer. ideal: {types, max_miles, keywords}. | `prospects` (array), `ideal` (object), `n` (integer (optional)) |
| `prospect_outreach_brief` | Brief for drafting a <=120-word email in the owner's voice. Drafts must be approved before sending. | `prospect` (object), `owner_voice` (object), `offer` (string) |

Shared tools available in every workflow: `connections_status`, `live_status`, `live_pull`, `list_pending_approvals`, `decide_approval`, `pilot_start`, `pilot_measure`, `pilot_report`.
