---
name: lead-response
description: After-Hours Lead Response: Every inquiry gets a fast, helpful reply - even at 10pm - using answers you approved. Use when a small-business owner asks about this, or when the scheduled After-Hours Lead Response agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# After-Hours Lead Response

## Goal
Every inquiry gets a fast, helpful reply - even at 10pm - using answers you approved.

## Data sources (try in order)
- Inputs come from the owner's email, documents or a Sheet. Ask for them if missing.

## Before you start
- Confirm the business and period. Needed: Your FAQ, service area and pricing ranges; Approved reply templates; Calendar with open slots.
- Do all math with the OpenWorks tools (leads_classify_and_draft), not in your head.

## Steps
1. Classify each inquiry with `leads_classify_and_draft`.
2. Emergency: reply with the emergency line and next slot.
3. Booking/general: reply from template; auto-send only if the template is marked auto-OK.
4. Quote/complaint: draft for owner, do not send.
5. Morning summary: leads, replies, bookings.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Only owner-approved templates are ever sent automatically
- Complaints and quotes always go to the owner
- SMS only with consent
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Customer name, contact and message. Keep in the business inbox/CRM.
