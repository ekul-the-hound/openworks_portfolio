---
name: po-invoice-match
description: PO / Shipment / Invoice Match: Catch vendor billing errors and chargebacks before you pay them. Use when a small-business owner asks about this, or when the scheduled PO / Shipment / Invoice Match agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# PO / Shipment / Invoice Match

## Goal
Catch vendor billing errors and chargebacks before you pay them.

## Data sources (try in order)
- **QuickBooks Online:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (P&L, A/R Aging Detail, Transaction Detail exports).

## Before you start
- Confirm the business and period. Needed: Purchase orders (Sheet/QuickBooks/email); Receiving or shipping records (packing slips, ASNs, BOLs); Vendor invoices (email/PDF).
- Do all math with the OpenWorks tools (match_three_way, match_dispute_letter), not in your head.

## Steps
1. Extract PO, shipment and invoice lines (po, sku, qty, price).
2. Call `match_three_way`.
3. Group issues by vendor; total the impact.
4. Call `match_dispute_letter` per vendor and queue for approval.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Every dispute letter is approved before sending
- No invoice is paid or held automatically
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Vendor pricing and order data. No personal data.
