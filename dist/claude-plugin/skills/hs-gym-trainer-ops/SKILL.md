---
name: hs-gym-trainer-ops
description: Gym Owner & Personal Trainer Operations (Hot Springs): Renew packages before they run out, pay trainers right, keep clients showing up and progressing. Use when a small-business owner asks about this, or when the scheduled Gym Owner & Personal Trainer Operations (Hot Springs) agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# Gym Owner & Personal Trainer Operations (Hot Springs)

## Goal
Renew packages before they run out, pay trainers right, keep clients showing up and progressing.

## Data sources (try in order)
- **Square:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (Transactions, Item Sales and Payouts exports).
- **QuickBooks Online:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (P&L, A/R Aging Detail, Transaction Detail exports).
- **Stripe:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (Payouts and Invoices exports).

## Before you start
- Confirm the business and period. Needed: Package sales (Square/Mindbody export): client, trainer, sessions bought/used, expiry, price; Completed sessions by trainer; Trainer pay terms (per session or % split) and available hours; Attendance last 4 weeks per client; Workout log for main lifts (optional); Leads with source and trial outcome.
- Do all math with the OpenWorks tools (hs_demand_calendar, hs_trainer_packages, hs_trainer_payouts, hs_trainer_clients, hs_fitness_churn), not in your head.

## Steps
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_trainer_packages`; list renewals and expiring sessions first, plus the prepaid-session liability.
3. Call `hs_trainer_payouts` for the pay period; show pay, gym share and utilization per trainer.
4. Call `hs_trainer_clients`; draft check-ins for slipping clients (only those who opted in to texts) and show load suggestions for each trainer to accept or change.
5. For membership churn across the whole gym, also run `hs_fitness_churn`.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Trainer payroll is approved by the owner before it's paid
- Load/program changes are the trainer's call
- Any pain or injury report stops progression and is referred to a doctor/PT
- Client messages only with consent
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Client names, attendance and workout numbers stay in your booking/training apps. No medical or health-condition details.
