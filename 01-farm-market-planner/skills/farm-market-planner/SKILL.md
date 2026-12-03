---
name: farm-market-planner
description: Farm Market Planner: Know what to pick, what to load and what to charge before every market. Use when a small-business owner asks about this, or when the scheduled Farm Market Planner agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# Farm Market Planner

## Goal
Know what to pick, what to load and what to charge before every market.

## Data sources (try in order)
- **Square:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (Transactions, Item Sales and Payouts exports).

## Before you start
- Confirm the business and period. Needed: Past market sales (Square/Shopify export or a simple Sheet: date, market, crop, brought, sold, price); Harvest on hand this week (rough counts are fine); Truck capacity in pounds.
- Do all math with the OpenWorks tools (farm_sunday_plan, farm_forecast, farm_planting_plan), not in your head.

## Steps
1. Load the sales history and this week's on-hand counts.
2. Call `farm_sunday_plan` with crops (price, cost, weight, shelf_days), sales history, on-hand and truck capacity.
3. Show the pick list, the low/likely/high range per crop and the price card. Say plainly that ranges are estimates.
4. Flag fast-spoiling crops (shelf_days <= 3) where the load is close to the high end - suggest a markdown time.
5. After market, ask what came home and log sold = brought - came home. Report sell-through %.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Price changes on the price card are suggestions; the owner sets final prices
- Nothing is sent to customers by this workflow
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Sales and harvest numbers only. No customer personal data. Stays in the owner's Sheet / workspace.
