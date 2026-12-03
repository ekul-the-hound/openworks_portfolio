---
name: hs-tourist-retail
description: Tourist Retail Merchandising Planner (Hot Springs): Staff and stock for race weekends and summer, mark down what doesn't move, settle consignors fast. Use when a small-business owner asks about this, or when the scheduled Tourist Retail Merchandising Planner (Hot Springs) agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# Tourist Retail Merchandising Planner (Hot Springs)

## Goal
Staff and stock for race weekends and summer, mark down what doesn't move, settle consignors fast.

## Data sources (try in order)
- **Square:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (Transactions, Item Sales and Payouts exports).
- **Shopify:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (Orders, Products and Inventory exports).

## Before you start
- Confirm the business and period. Needed: Sales by hour and SKU (Square/Shopify); Units received; Consignment sales.
- Do all math with the OpenWorks tools (hs_demand_calendar, hs_retail_plan, hs_retail_consignment, compliance_lint), not in your head.

## Steps
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_retail_plan` for the coming weekend.
3. Monthly: `hs_retail_consignment`.
4. Lint new listings with kind=gem_claims.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Schedules, markdowns and listings approved by the owner
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Sales data only.
