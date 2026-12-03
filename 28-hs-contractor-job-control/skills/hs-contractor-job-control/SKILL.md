---
name: hs-contractor-job-control
description: Contractor Job Costing & Change Orders (Hot Springs): Know which jobs are going over while you can still fix them, and bill every change. Use when a small-business owner asks about this, or when the scheduled Contractor Job Costing & Change Orders (Hot Springs) agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# Contractor Job Costing & Change Orders (Hot Springs)

## Goal
Know which jobs are going over while you can still fix them, and bill every change.

## Data sources (try in order)
- **QuickBooks Online:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (P&L, A/R Aging Detail, Transaction Detail exports).

## Before you start
- Confirm the business and period. Needed: Estimate by category; Actual costs by job (QuickBooks class/project); Last work dates.
- Do all math with the OpenWorks tools (hs_demand_calendar, hs_contractor_job_control, hs_contractor_change_order, trades_route_invoice), not in your head.

## Steps
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_contractor_job_control`.
3. Draft change orders with `hs_contractor_change_order`.
4. Show lien deadlines under 14 days.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Change orders signed by the customer before work
- Lien notices reviewed by the owner/attorney
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Customer and job data.
