---
name: hs-hvac-plumbing-capacity
description: HVAC & Plumbing Capacity Planner (Hot Springs): Forecast calls from the weather, stop buying leads you can't run, and sell maintenance agreements on slow days. Use when a small-business owner asks about this, or when the scheduled HVAC & Plumbing Capacity Planner (Hot Springs) agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# HVAC & Plumbing Capacity Planner (Hot Springs)

## Goal
Forecast calls from the weather, stop buying leads you can't run, and sell maintenance agreements on slow days.

## Data sources (try in order)
- **QuickBooks Online:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (P&L, A/R Aging Detail, Transaction Detail exports).

## Before you start
- Confirm the business and period. Needed: Average calls/day; 7-day high/low forecast; Number of techs; Customer list with 24-month spend and equipment age.
- Do all math with the OpenWorks tools (hs_demand_calendar, hs_hvac_capacity, trades_estimate), not in your head.

## Steps
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_hvac_capacity` with the forecast.
3. Over capacity: recommend pausing lead ads; slow days: push agreements.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Ad changes and campaigns approved by the owner
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Customer names/addresses from QuickBooks.
