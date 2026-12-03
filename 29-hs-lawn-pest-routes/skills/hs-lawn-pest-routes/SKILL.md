---
name: hs-lawn-pest-routes
description: Lawn, Landscape & Pest Route Planner (Hot Springs): Tighter routes, more revenue per hour and clean application records. Use when a small-business owner asks about this, or when the scheduled Lawn, Landscape & Pest Route Planner (Hot Springs) agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# Lawn, Landscape & Pest Route Planner (Hot Springs)

## Goal
Tighter routes, more revenue per hour and clean application records.

## Data sources (try in order)
- **QuickBooks Online:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (P&L, A/R Aging Detail, Transaction Detail exports).

## Before you start
- Confirm the business and period. Needed: Recurring stops with lat/lon; Route revenue and hours; Application records.
- Do all math with the OpenWorks tools (hs_demand_calendar, hs_lawn_routes), not in your head.

## Steps
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_lawn_routes`.
3. Fix any record with missing fields before filing.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Route changes approved by the owner
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Customer addresses stay in your system.
