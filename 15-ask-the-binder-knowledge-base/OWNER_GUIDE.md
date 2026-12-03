# Ask the Binder (Company Knowledge Base)

**Ask a question, get the answer from your own manuals and SOPs - with the page it came from.**

| | |
|---|---|
| **Who it's for** | Manufacturers, repair shops, property managers and any team with manuals, drawings and SOPs. |
| **Time to set up** | about 5 minutes with demo data · 15–30 minutes on your own data |
| **Runs on** | ChatGPT Business (plugin + Workspace Agent) or Claude (plugin / connector) |
| **Reads from** | none (email, documents or a Sheet) |
| **Schedule** | On demand |
| **Main result** | Minutes to find a document (reference: ~1 hour -> 4.5 minutes reported by Kuken) |

**Contents:** [Problem](#the-problem) · [Quick start](#5-minute-quick-start-demo-data) · [Checklist](#before-you-start-checklist) · [Data](#step-1-get-your-data-in-pick-one-route-per-system) · [Install](#step-2-install-the-plugin) · [Schedule](#step-3-put-it-on-a-schedule) · [First run](#step-4-first-run-on-your-data) · [Routine](#weekly-routine) · [Approvals](#what-never-happens-automatically) · [Prompts](#prompts-you-can-copy) · [Inputs](#input-format) · [Measure](#measure-the-result-pilot) · [Troubleshooting](#troubleshooting) · [Tools](#tool-reference)

## The problem
"Only Dave knows where the drawings are and how we set up the old press. Dave retires in March."

## What you get
Instant answers with citations from your documents; safety-critical questions always go to a qualified person with the sources attached.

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
   pytest 15-ask-the-binder-knowledge-base -v
   ```
3. **Connect the server to your AI app** (pick one):
   - *Claude Desktop:* add the `openworks` block from the main README to `%APPDATA%\Claude\claude_desktop_config.json`, then restart Claude.
   - *ChatGPT desktop app:* open the `D:\openworks` folder in the app (it reads `.agents/plugins/marketplace.json`) and enable **openworks-workflow-kit**.
   - *ChatGPT on the web:* see [docs/REMOTE_SERVER_AND_LOGIN.md](../docs/REMOTE_SERVER_AND_LOGIN.md).
4. **Paste this prompt:**
   > Use the ask-the-binder skill on 15-ask-the-binder-knowledge-base/demo-data: how do I change the press die?

   You should get a one-sentence answer, a table of numbers, and any items waiting for approval. Nothing is sent anywhere.

## Before you start (checklist)
- [ ] Owner is present and can sign in to their own accounts
- [ ] ChatGPT **Business** workspace (OpenWorks businesses get 3 months free) or Claude Pro/Team/Enterprise
- [ ] Python 3.10+ installed (only for the local server; not needed with a hosted server)
- [ ] Manuals, SOPs, drawings index, spec sheets (PDF/Docs)
- [ ] `connections.example.json` copied to `%USERPROFILE%\openworks-data\connections.json`
- [ ] Before/after numbers written down (see [Measure the result](#measure-the-result-pilot))

## Step 1: Get your data in
This workflow doesn't need accounting or POS access. The inputs below come from email, documents or a Google Sheet. Connect Gmail/Outlook and Google Drive/SharePoint in ChatGPT or Claude (**Connectors**) so the AI can read them, or paste them in.

## Step 2: Install the plugin
**ChatGPT (Business)**
1. An admin turns on developer mode: **Workspace settings → Permissions & roles → Developer mode / custom MCP**.
2. You: **Settings → Apps → Advanced settings → Developer mode ON**.
3. Desktop: open `D:\openworks` in the ChatGPT desktop app and enable **openworks-workflow-kit** when prompted. Web: **Plugins → + → Add custom MCP server** with your hosted URL ([login guide](../docs/REMOTE_SERVER_AND_LOGIN.md)).
4. Start a new chat, then **+** → turn on **openworks-workflow-kit**. Type *"use the ask-the-binder skill"* to confirm it loads.

**Claude**
1. Claude Code: `/plugin marketplace add D:\openworks` then `/plugin install openworks-workflow-kit@openworks`.
2. Claude Desktop: add the MCP block from the main README and upload `skills/ask-the-binder/SKILL.md` under **Settings → Capabilities → Skills**.
3. Remote: **Settings → Connectors → Add custom connector** with your hosted URL.

## Step 3: Put it on a schedule
**ChatGPT:** **Agents → New workspace agent**
- **Name:** Ask the Binder (Company Knowledge Base)
- **Schedule:** On demand
- **Tools:** openworks-workflow-kit + the connectors from Step 1
- **Approvals:** require approval for every send, post, payment or change
- **Instructions** (paste):
  ```
  You run the "Ask the Binder (Company Knowledge Base)" workflow for this business on schedule (On demand). Use the ask-the-binder skill and the OpenWorks tools for every number. Get data from none (email, documents or a Sheet) using connections_status to pick the route. Produce: a one-sentence summary, a table of key numbers, and the items waiting for approval. Never send, post, pay or change anything yourself. Queue it for the owner's approval. If data is missing or thin, say exactly what's missing.
  ```

**Claude:** create a **scheduled task** with the same timing and paste the same instructions.

## Step 4: First run on your data
1. Run it by hand once: *"Run the Ask the Binder (Company Knowledge Base) for this week using my real data."*
2. Compare 2–3 numbers against something the owner already trusts (a bank statement, the POS report).
3. Fix any column or date-range mismatches (see [Input format](#input-format)).
4. Approve or reject the queued items together, so the owner sees how approvals work.

## Weekly routine
1. Search the binder with `binder_search`.
2. Answer only from returned text; cite source and section.
3. If nothing relevant is found, say so - do not guess.
4. If needs_human is true, give sources and tell them to confirm with a qualified person.

Typical time: **10–20 minutes** of owner review per run.

## What never happens automatically
- Safety-critical questions (lockout/tagout, voltage, chemicals, forklifts) are escalated to a human
- Messages, posts, payments and changes to your systems are only **queued**. The owner approves each one (`list_pending_approvals` → `decide_approval`), and every decision goes in the audit log.
- No passwords, API keys, card or bank numbers are ever typed into the chat.

## Prompts you can copy
- *"Run the Ask the Binder (Company Knowledge Base) for this week."*
- *"Show only what needs my approval."*
- *"Compare this week to last week and explain the biggest change in one sentence."*
- *"Which inputs are missing or look wrong?"*
- *"Start a pilot for this workflow with metrics "Minutes to find a document (reference: ~1 hour -> 4.5 minutes reported by Kuken)", "Questions answered without interrupting senior staff"."*

## Input format
These are the fields the tools expect. The demo file `demo-data/demo.json` has a full example. CSV exports are mapped to these fields automatically or by the AI.

| Field | What it is | Example (demo data) |
|---|---|---|
| `docs` | map of name → value | `{"SOP-12 Press die change.md": "To change the press die: 1) Shut down press and apply l…` |

## Your data
Internal documents stay in the company drive; answers cite the source file.

## Measure the result (pilot)
Write down the "before" numbers on day one and measure the same way afterward. Full method: [pilot/PILOT_PLAN.md](../pilot/PILOT_PLAN.md).

| Measure | Before | After | How measured (same both times) |
|---|---|---|---|
| Minutes to find a document (reference: ~1 hour -> 4.5 minutes reported by Kuken) | | | |
| Questions answered without interrupting senior staff | | | |

In chat: *"Start a pilot for [business] using workflow \"Ask the Binder (Company Knowledge Base)\" with metrics "Minutes to find a document (reference: ~1 hour -> 4.5 minutes reported by Kuken)", "Questions answered without interrupting senior staff"."* Then record "baseline" now and "after" later. *"Show the pilot report"* gives you a before/after table you can share once the owner signs [the consent form](../pilot/CONSENT_FORM.md).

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
Scanned drawings need OCR; very old documents may be wrong - keep a 'last reviewed' date.

## 60-minute workshop outline (teach the owner to run it alone)
1. 10 min: list the questions people ask Dave
2. 20 min: gather docs
3. 20 min: test 10 questions
4. 10 min: fix gaps

## Tool reference
| Tool | What it does | Inputs |
|---|---|---|
| `binder_search` | Search company documents and return cited passages. Safety-critical questions are flagged for a human. | `question` (string), `documents` (object), `k` (integer (optional)) |

Shared tools available in every workflow: `connections_status`, `live_status`, `live_pull`, `list_pending_approvals`, `decide_approval`, `pilot_start`, `pilot_measure`, `pilot_report`.
