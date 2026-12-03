---
name: inventory-reorder
description: Inventory Dashboard & Reorder List: Never run out of your bestsellers; stop buying what doesn't move. Use when a small-business owner asks about this, or when the scheduled Inventory Dashboard & Reorder List agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# Inventory Dashboard & Reorder List

## Goal
Never run out of your bestsellers; stop buying what doesn't move.

## Data sources (try in order)
- **Square:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (Transactions, Item Sales and Payouts exports).
- **Shopify:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (Orders, Products and Inventory exports).

## Before you start
- Confirm the business and period. Needed: POS item sales (Square, Shopify, Lightspeed or CSV); On-hand counts; Vendor lead times and case sizes.
- Do all math with the OpenWorks tools (inventory_reorder_list), not in your head.

## Steps
1. Load daily sales (last 4-8 weeks), on-hand, lead time and case qty.
2. Call `inventory_reorder_list`.
3. List dead stock (no sale in 60+ days) with a markdown suggestion.
4. Build or refresh the dashboard; owner approves orders.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Owner approves the reorder list before any PO goes out
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Sales and stock data. No customer data.
