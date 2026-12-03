---
name: ask-the-binder
description: Ask the Binder (Company Knowledge Base): Ask a question, get the answer from your own manuals and SOPs - with the page it came from. Use when a small-business owner asks about this, or when the scheduled Ask the Binder (Company Knowledge Base) agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# Ask the Binder (Company Knowledge Base)

## Goal
Ask a question, get the answer from your own manuals and SOPs - with the page it came from.

## Data sources (try in order)
- Inputs come from the owner's email, documents or a Sheet. Ask for them if missing.

## Before you start
- Confirm the business and period. Needed: Manuals, SOPs, drawings index, spec sheets (PDF/Docs).
- Do all math with the OpenWorks tools (binder_search), not in your head.

## Steps
1. Search the binder with `binder_search`.
2. Answer only from returned text; cite source and section.
3. If nothing relevant is found, say so - do not guess.
4. If needs_human is true, give sources and tell them to confirm with a qualified person.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Safety-critical questions (lockout/tagout, voltage, chemicals, forklifts) are escalated to a human
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Internal documents stay in the company drive; answers cite the source file.
