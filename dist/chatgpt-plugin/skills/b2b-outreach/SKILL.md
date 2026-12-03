---
name: b2b-outreach
description: B2B Prospecting & Outreach: Find the right local buyers and send short emails that sound like you. Use when a small-business owner asks about this, or when the scheduled B2B Prospecting & Outreach agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# B2B Prospecting & Outreach

## Goal
Find the right local buyers and send short emails that sound like you.

## Data sources (try in order)
- Inputs come from the owner's email, documents or a Sheet. Ask for them if missing.

## Before you start
- Confirm the business and period. Needed: Your ideal customer (types, distance, what they care about); A few emails you've written; Your offer.
- Do all math with the OpenWorks tools (prospect_shortlist, prospect_outreach_brief), not in your head.

## Steps
1. Research local businesses that match the profile; record why each fits.
2. Call `prospect_shortlist`.
3. For the top prospects, call `prospect_outreach_brief` and write <=120-word emails in the owner's voice.
4. Queue for approval; log replies and report reply rate.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Every email is approved before it's sent
- No buying lists or scraping personal emails - business contacts only
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Business contact info from public sources. Honor unsubscribe requests (CAN-SPAM).
