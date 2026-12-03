---
name: hs-chiro-wellness
description: Chiropractic & PT Care-Plan Adherence (Hot Springs): See where patients drop out of care plans and which hours to open or consolidate. Use when a small-business owner asks about this, or when the scheduled Chiropractic & PT Care-Plan Adherence (Hot Springs) agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# Chiropractic & PT Care-Plan Adherence (Hot Springs)

## Goal
See where patients drop out of care plans and which hours to open or consolidate.

## Data sources (try in order)
- **Square:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (Transactions, Item Sales and Payouts exports).

## Before you start
- Confirm the business and period. Needed: Care-plan summary (prescribed vs completed visits, active/inactive); Fill % by hour.
- Do all math with the OpenWorks tools (hs_demand_calendar, hs_chiro_adherence), not in your head.

## Steps
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_chiro_adherence`.
3. Suggest a check-in at the visit before the typical drop-off.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Patient messages only with consent, through the clinic's system
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: De-identified counts.
