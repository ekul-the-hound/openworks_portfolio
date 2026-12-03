---
name: cash-reconciliation
description: Daily Cash Reconciliation: POS sales matched to bank deposits every day, across every location. Use when a small-business owner asks about this, or when the scheduled Daily Cash Reconciliation agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# Daily Cash Reconciliation

## Goal
POS sales matched to bank deposits every day, across every location.

## Data sources (try in order)
- **Square:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (Transactions, Item Sales and Payouts exports).
- **QuickBooks Online:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (P&L, A/R Aging Detail, Transaction Detail exports).

## Before you start
- Confirm the business and period. Needed: POS end-of-day reports per location; Bank deposit export (CSV).
- Do all math with the OpenWorks tools (cashrec_reconcile), not in your head.

## Steps
1. Load POS daily totals and deposits.
2. Call `cashrec_reconcile` (tolerance $5, lag 3 days).
3. Show issues first: missing deposits, variances, unmatched deposits.
4. Summarize by location; ask manager for explanations.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Manager signs off on every variance explanation
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Read-only financial data (the Ted Taylor case gave ChatGPT read-only access to sales/labor data). No bank logins in the AI.
