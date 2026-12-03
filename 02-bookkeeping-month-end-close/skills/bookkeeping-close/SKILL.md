---
name: bookkeeping-close
description: Bookkeeping & Month-End Close: Categorized books, flagged problems and an accountant-ready close packet every month. Use when a small-business owner asks about this, or when the scheduled Bookkeeping & Month-End Close agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# Bookkeeping & Month-End Close

## Goal
Categorized books, flagged problems and an accountant-ready close packet every month.

## Data sources (try in order)
- **QuickBooks Online:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (P&L, A/R Aging Detail, Transaction Detail exports).

## Before you start
- Confirm the business and period. Needed: Bank/card transactions (QuickBooks or Xero connection, read-only to start; or CSV exports); Bank statement ending balances; Receipts (photos or email) - optional.
- Do all math with the OpenWorks tools (books_categorize, books_anomalies, books_close_packet, books_cash_forecast, books_monthly_summary, books_cpa_worksheet), not in your head.

## Steps
1. Pull last period's transactions (read-only).
2. Call `books_categorize` for each; collect anything with needs_review=true into a review list.
3. Call `books_anomalies` and list duplicates, new subscriptions, price increases and unusually large bills.
4. Reconcile each account to the statement balance; list unmatched items.
5. Call `books_close_packet` and `books_monthly_summary`. Present: summary sentence, open items, review list.
6. Ask the owner to approve categories before anything is written back.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Nothing is posted to the ledger without owner approval
- Low-confidence categories (< 0.75) always go to review
- The tax figure is a planning worksheet for the CPA, never filed or paid by AI
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Financial data. Start read-only. No bank credentials are entered into ChatGPT/Claude - use the accounting app's own connector. Keep the packet in the owner's Drive.
