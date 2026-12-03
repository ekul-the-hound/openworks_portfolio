---
name: hs-senior-care-census
description: Senior Care Census & Staffing Planner (Hot Springs): Keep beds full, overtime down and know which referral sources actually produce move-ins. Use when a small-business owner asks about this, or when the scheduled Senior Care Census & Staffing Planner (Hot Springs) agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# Senior Care Census & Staffing Planner (Hot Springs)

## Goal
Keep beds full, overtime down and know which referral sources actually produce move-ins.

## Data sources (try in order)
- **QuickBooks Online:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (P&L, A/R Aging Detail, Transaction Detail exports).

## Before you start
- Confirm the business and period. Needed: Census counts; Timesheets; Inquiry/tour/move-in counts by source; Private-pay aging (QuickBooks).
- Do all math with the OpenWorks tools (hs_demand_calendar, hs_senior_census), not in your head.

## Steps
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_senior_census`.
3. Show overtime caregivers and the best referral source.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Family communications reviewed by staff
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: No resident health information.
