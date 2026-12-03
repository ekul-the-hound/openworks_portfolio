---
name: hs-salon-chair-utilization
description: Salon & Barber Chair Utilization (Hot Springs): Fill empty chairs with clients who are overdue - only the ones who said yes to texts. Use when a small-business owner asks about this, or when the scheduled Salon & Barber Chair Utilization (Hot Springs) agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# Salon & Barber Chair Utilization (Hot Springs)

## Goal
Fill empty chairs with clients who are overdue - only the ones who said yes to texts.

## Data sources (try in order)
- **Square:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (Transactions, Item Sales and Payouts exports).

## Before you start
- Confirm the business and period. Needed: Visit history (Square Appointments); Stylist capacity and booked hours; SMS consent list.
- Do all math with the OpenWorks tools (hs_demand_calendar, hs_salon_rebook), not in your head.

## Steps
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_salon_rebook`.
3. Draft fill-in offers only for `text_offer_ok` clients; queue for approval.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Every text approved; consent + quiet hours enforced
- Honor STOP immediately
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Client names and phone numbers stay in the booking system.
