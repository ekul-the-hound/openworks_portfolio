---
name: hs-spa-bathhouse-yield
description: Bathhouse & Spa Yield and Gift-Card Manager (Hot Springs): Price treatments to demand, fill the winter lull with locals packages and keep gift-card liability straight. Use when a small-business owner asks about this, or when the scheduled Bathhouse & Spa Yield and Gift-Card Manager (Hot Springs) agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# Bathhouse & Spa Yield and Gift-Card Manager (Hot Springs)

## Goal
Price treatments to demand, fill the winter lull with locals packages and keep gift-card liability straight.

## Data sources (try in order)
- **Square:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (Transactions, Item Sales and Payouts exports).
- **QuickBooks Online:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (P&L, A/R Aging Detail, Transaction Detail exports).

## Before you start
- Confirm the business and period. Needed: Service menu and base prices; Bookings and revenue (Square); Gift cards sold/redeemed.
- Do all math with the OpenWorks tools (hs_demand_calendar, hs_spa_yield, hs_spa_gift_cards), not in your head.

## Steps
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_spa_yield` for the next 30 days.
3. Draft a locals package for low-index days.
4. Call `hs_spa_gift_cards` monthly.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Price changes and packages approved by the owner
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Booking aggregates; no client health info.
