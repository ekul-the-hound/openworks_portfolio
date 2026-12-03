---
name: hs-fitness-churn
description: Gym & Studio Churn Early Warning (Hot Springs): Spot members who are about to quit and fix class times that don't fill. Use when a small-business owner asks about this, or when the scheduled Gym & Studio Churn Early Warning (Hot Springs) agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# Gym & Studio Churn Early Warning (Hot Springs)

## Goal
Spot members who are about to quit and fix class times that don't fill.

## Data sources (try in order)
- **Square:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (Transactions, Item Sales and Payouts exports).
- **Stripe:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (Payouts and Invoices exports).

## Before you start
- Confirm the business and period. Needed: Visits last 4 weeks vs prior 4; Failed payments (Square); Class capacity and attendance.
- Do all math with the OpenWorks tools (hs_demand_calendar, hs_fitness_churn), not in your head.

## Steps
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_fitness_churn`.
3. Draft check-ins for at-risk members who can be texted; queue for approval.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Every message approved; consent enforced
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Member contact data stays in your system.
