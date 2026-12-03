---
name: hs-cpa-close-board
description: Accounting Firm Multi-Client Close Board (Hot Springs): See which clients are ready to close, which are blocked and what to ask each one for. Use when a small-business owner asks about this, or when the scheduled Accounting Firm Multi-Client Close Board (Hot Springs) agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# Accounting Firm Multi-Client Close Board (Hot Springs)

## Goal
See which clients are ready to close, which are blocked and what to ask each one for.

## Data sources (try in order)
- **QuickBooks Online:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (P&L, A/R Aging Detail, Transaction Detail exports).

## Before you start
- Confirm the business and period. Needed: Per-client QuickBooks status (bank sync age, uncategorized, W-9s, unreconciled).
- Do all math with the OpenWorks tools (hs_demand_calendar, hs_cpa_close_board, books_close_packet), not in your head.

## Steps
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_cpa_close_board`.
3. Queue document requests for staff approval.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Client emails approved by staff
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Client financial data stays in QuickBooks.
