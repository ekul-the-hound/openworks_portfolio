---
name: collections-cash-flow
description: Collections & Cash Flow: Get paid faster without awkward calls: ranked overdue list, polite reminders you approve, pay-now links. Use when a small-business owner asks about this, or when the scheduled Collections & Cash Flow agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# Collections & Cash Flow

## Goal
Get paid faster without awkward calls: ranked overdue list, polite reminders you approve, pay-now links.

## Data sources (try in order)
- **QuickBooks Online:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (P&L, A/R Aging Detail, Transaction Detail exports).
- **Stripe:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (Payouts and Invoices exports).

## Before you start
- Confirm the business and period. Needed: Open invoices (QuickBooks/Xero/Square/Stripe or a Sheet); Customer contact info and whether they agreed to texts; Payment link provider (Stripe, Square or QuickBooks Payments).
- Do all math with the OpenWorks tools (collections_risk, collections_queue_reminder, list_pending_approvals, decide_approval, collections_dso), not in your head.

## Steps
1. Load open invoices and each customer's payment history.
2. Call `collections_risk` per invoice; sort highest risk and largest $ first.
3. For each invoice that is due for a step, call `collections_queue_reminder` (pass sms_consent from the customer record).
4. Show the approval list with tone, channel and pay link. Never send anything yourself.
5. Report DSO by customer and anyone who should be on deposit-required terms.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Every reminder waits for owner approval
- Texts only go to customers with recorded SMS consent - otherwise email
- Payment plans and write-offs are always the owner's call
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Customer names, emails, phone numbers and invoice amounts. Store consent records. No card or bank numbers are handled - payment links come from the processor.
