---
name: hs-dental-production
description: Dental Production & Recall Planner (PHI-free) (Hot Springs): Know by mid-month if you'll hit the production goal, and how many hygiene openings recall should fill. Use when a small-business owner asks about this, or when the scheduled Dental Production & Recall Planner (PHI-free) (Hot Springs) agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# Dental Production & Recall Planner (PHI-free) (Hot Springs)

## Goal
Know by mid-month if you'll hit the production goal, and how many hygiene openings recall should fill.

## Data sources (try in order)
- **QuickBooks Online:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (P&L, A/R Aging Detail, Transaction Detail exports).

## Before you start
- Confirm the business and period. Needed: Day sheet / production summary (Dentrix, Eaglesoft, Open Dental); Recall due vs scheduled counts; Deposits by payer (QuickBooks).
- Do all math with the OpenWorks tools (hs_demand_calendar, hs_dental_production, compliance_lint), not in your head.

## Steps
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_dental_production`.
3. If not on track, show the daily amount needed and the recall openings to fill.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Patient outreach runs in the practice's BAA-covered system
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Counts and dollars only - no patient data.
