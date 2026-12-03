---
name: hs-auto-repair-metrics
description: Auto Repair Margin & Comeback Tracker (Hot Springs): Know your real labor rate, which tech has comebacks and which declined work to follow up. Use when a small-business owner asks about this, or when the scheduled Auto Repair Margin & Comeback Tracker (Hot Springs) agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# Auto Repair Margin & Comeback Tracker (Hot Springs)

## Goal
Know your real labor rate, which tech has comebacks and which declined work to follow up.

## Data sources (try in order)
- **QuickBooks Online:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (P&L, A/R Aging Detail, Transaction Detail exports).
- **Square:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (Transactions, Item Sales and Payouts exports).

## Before you start
- Confirm the business and period. Needed: Repair orders (tech, labor sales, billed hours, parts sales/cost, comeback); Hours clocked.
- Do all math with the OpenWorks tools (hs_demand_calendar, hs_auto_shop_metrics, inventory_reorder_list), not in your head.

## Steps
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_auto_shop_metrics`.
3. Use `inventory_reorder_list` for tires.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Customer follow-ups approved and consent-checked
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Customer data stays in the shop system.
