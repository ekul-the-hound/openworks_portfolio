---
name: trades-estimating
description: Trades Estimating & Job Costing: Walk the job, talk into your phone, send a good/better/best quote the same day - and know which jobs make money. Use when a small-business owner asks about this, or when the scheduled Trades Estimating & Job Costing agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# Trades Estimating & Job Costing

## Goal
Walk the job, talk into your phone, send a good/better/best quote the same day - and know which jobs make money.

## Data sources (try in order)
- **QuickBooks Online:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (P&L, A/R Aging Detail, Transaction Detail exports).

## Before you start
- Confirm the business and period. Needed: Supplier price list (export/PDF); Past jobs: estimated vs actual hours; Job list (number, address, customer).
- Do all math with the OpenWorks tools (trades_estimate, trades_extract_quote, trades_route_invoice, trades_win_rate), not in your head.

## Steps
1. Turn notes/photos into line items (`trades_estimate`). For photos, describe what you see and confirm counts with the contractor.
2. Price with the supplier list; show good/better/best and the code reminder list with its disclaimer.
3. For supplier quote text/PDFs, call `trades_extract_quote` and show lines needing review.
4. For invoices, call `trades_route_invoice`; flag low confidence or over budget.
5. Monthly: compare estimates vs actuals and update the labor ratio.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Every quote is reviewed and sent by the contractor
- Bills are approved before payment
- Code list is a reminder, not a compliance determination
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Customer names/addresses and pricing. Keep job folders in the contractor's Drive.
