---
name: vendor-price-monitor
description: Vendor Price Monitor: Know the moment a supplier raises prices - and who's cheapest for what you buy. Use when a small-business owner asks about this, or when the scheduled Vendor Price Monitor agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# Vendor Price Monitor

## Goal
Know the moment a supplier raises prices - and who's cheapest for what you buy.

## Data sources (try in order)
- **QuickBooks Online:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (P&L, A/R Aging Detail, Transaction Detail exports).
- **Square:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (Transactions, Item Sales and Payouts exports).

## Before you start
- Confirm the business and period. Needed: Supplier price sheets/catalog exports or website pages; Your usual items and monthly quantities.
- Do all math with the OpenWorks tools (vendors_price_changes, vendors_best_vendor), not in your head.

## Steps
1. Collect this week's prices per (vendor, sku); keep last week's.
2. Call `vendors_price_changes` (3% threshold).
3. Call `vendors_best_vendor` with quantities; report savings.
4. Draft POs only when asked; owner approves.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Purchase orders are approved by the owner
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Supplier prices only.
