---
name: labor-scheduling
description: Sales-vs-Labor Scheduling: A schedule that matches your busy hours - so you're not paying four people to stand around at 3pm. Use when a small-business owner asks about this, or when the scheduled Sales-vs-Labor Scheduling agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# Sales-vs-Labor Scheduling

## Goal
A schedule that matches your busy hours - so you're not paying four people to stand around at 3pm.

## Data sources (try in order)
- **Square:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (Transactions, Item Sales and Payouts exports).

## Before you start
- Confirm the business and period. Needed: Hourly sales (POS); Current schedule (7shifts/Homebase/Sheet); Target sales per labor hour.
- Do all math with the OpenWorks tools (labor_recommend), not in your head.

## Steps
1. Load last 4 weeks of hourly sales; average by hour for next week.
2. Call `labor_recommend` with sales per labor hour and minimum staff.
3. Show over/under-staffed hours and labor %. Manager decides.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Manager builds and posts the schedule; AI only recommends
- Follow local predictive-scheduling laws
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Read-only sales and labor data; employee names only if the manager includes them.
