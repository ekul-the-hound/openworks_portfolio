---
name: hs-medical-practice
description: Medical Practice Access & Revenue Dashboard (PHI-free) (Hot Springs): Fill more of the schedule and shrink old A/R using de-identified numbers only. Use when a small-business owner asks about this, or when the scheduled Medical Practice Access & Revenue Dashboard (PHI-free) (Hot Springs) agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# Medical Practice Access & Revenue Dashboard (PHI-free) (Hot Springs)

## Goal
Fill more of the schedule and shrink old A/R using de-identified numbers only.

## Data sources (try in order)
- **QuickBooks Online:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (P&L, A/R Aging Detail, Transaction Detail exports).

## Before you start
- Confirm the business and period. Needed: Schedule summary by weekday/provider (slots, booked, no-shows); A/R aging by payer bucket (PM report or QuickBooks).
- Do all math with the OpenWorks tools (hs_demand_calendar, hs_medical_access, compliance_lint), not in your head.

## Steps
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Check any pasted text with `compliance_lint` (kind=phi); refuse if anything identifying appears.
3. Call `hs_medical_access` with aggregates only.
4. Recommend overbooking, recall pushes and payer follow-ups as templates.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Never paste patient names, DOBs, MRNs or notes
- Patient-facing messages go through the practice's BAA-covered system
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: De-identified aggregates only. ChatGPT Business has no BAA (per OpenAI's Help Center - confirm before use).
