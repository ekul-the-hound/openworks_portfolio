# Ask the Binder (Company Knowledge Base)

**Ask a question, get the answer from your own manuals and SOPs - with the page it came from.**

| | |
|---|---|
| Who it's for | Manufacturers, repair shops, property managers and any team with manuals, drawings and SOPs. |
| Runs on | ChatGPT Business (plugin + Workspace Agent) or Claude (skill + MCP) |
| Schedule | On demand |
| Connects to | Google Drive/SharePoint/Dropbox file search |
| Main result to measure | Minutes to find a document (reference: ~1 hour -> 4.5 minutes reported by Kuken) |

## The problem, in the owner's words
"Only Dave knows where the drawings are and how we set up the old press. Dave retires in March."

## What you get
Instant answers with citations from your documents; safety-critical questions always go to a qualified person with the sources attached.

## What you need before you start
- Manuals, SOPs, drawings index, spec sheets (PDF/Docs)

## Connect your systems
This workflow doesn't need accounting or POS data. Its inputs come from email, documents or a Sheet (see *What you need*).

## Set it up in ChatGPT (about 15 minutes)
1. Use a **ChatGPT Business** workspace (OpenWorks businesses get 3 months free). Workspace Agents and admin-managed plugins are workspace features.
2. Install the **openworks-workflow-kit** plugin (`dist/chatgpt-plugin/`). See the main README, *Install in ChatGPT*. The `ask-the-binder` skill comes with it.
3. Connect your systems as shown above. Start **read-only** wherever the app offers it.
4. Create a **Workspace Agent** named "Ask the Binder (Company Knowledge Base)". Give it the `ask-the-binder` skill, set the schedule (**On demand**) and require approval for everything under *What never happens automatically*.
5. Run it once by hand with the demo prompt below, then on your own data.

## Set it up in Claude (about 10 minutes)
1. Install `dist/claude-plugin/` (see the main README, *Install in Claude*). The skill and MCP server come with it.
2. Connect QuickBooks / Square / Shopify through Claude's connectors.
3. To run it on a schedule, create a scheduled task: On demand.

## Try it with the demo data
> Use the ask-the-binder skill on 15-ask-the-binder-knowledge-base/demo-data: how do I change the press die?

The demo business is fictional.

## Run it yourself (the routine)
1. Search the binder with `binder_search`.
2. Answer only from returned text; cite source and section.
3. If nothing relevant is found, say so - do not guess.
4. If needs_human is true, give sources and tell them to confirm with a qualified person.

## What never happens automatically
- Safety-critical questions (lockout/tagout, voltage, chemicals, forklifts) are escalated to a human

Proposed actions go to the OpenWorks approval queue (`list_pending_approvals` / `decide_approval`) with an audit log.

## Your data
Internal documents stay in the company drive; answers cite the source file.

## How we'll know it worked
| Measure | Before | After 4 weeks |
|---|---|---|
| Minutes to find a document (reference: ~1 hour -> 4.5 minutes reported by Kuken) | | |
| Questions answered without interrupting senior staff | | |

## Quality checks (evals)
```powershell
pytest 15-ask-the-binder-knowledge-base -v
```

## Limits
Scanned drawings need OCR; very old documents may be wrong - keep a 'last reviewed' date.

## 60-minute workshop outline
1. 10 min: list the questions people ask Dave
2. 20 min: gather docs
3. 20 min: test 10 questions
4. 10 min: fix gaps

## Tools this workflow uses
`binder_search`
