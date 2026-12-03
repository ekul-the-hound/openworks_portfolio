---
name: hs-restaurant-prime-cost
description: Restaurant Prime-Cost Forecaster (Hot Springs): Forecast covers around race days and the January slowdown, then turn it into a prep list, an order and a schedule. Use when a small-business owner asks about this, or when the scheduled Restaurant Prime-Cost Forecaster (Hot Springs) agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# Restaurant Prime-Cost Forecaster (Hot Springs)

## Goal
Forecast covers around race days and the January slowdown, then turn it into a prep list, an order and a schedule.

## Data sources (try in order)
- **Square:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (Transactions, Item Sales and Payouts exports).
- **QuickBooks Online:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (P&L, A/R Aging Detail, Transaction Detail exports).

## Before you start
- Confirm the business and period. Needed: Sales/covers by day for 8+ weeks (Square/Toast); Ingredient usage per cover for top items; On-hand counts; Average check, wage, target labor %.
- Do all math with the OpenWorks tools (hs_demand_calendar, hs_restaurant_plan, hs_restaurant_prime_cost), not in your head.

## Steps
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Average covers by weekday from the POS (8+ weeks).
3. Call `hs_restaurant_plan` -> forecast, order draft, labor plan.
4. Call out big dates by name (e.g. 'Arkansas Derby Saturday: +90%').
5. Monday: call `hs_restaurant_prime_cost` with last week's sales, COGS (QuickBooks bills) and labor; compare to target.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Purchase orders and the posted schedule are approved by the owner/manager
- No staff texts without consent
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Sales and cost aggregates; staff names only if the manager adds them.
