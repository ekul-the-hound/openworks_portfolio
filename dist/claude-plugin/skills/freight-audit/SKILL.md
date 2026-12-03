---
name: freight-audit
description: Freight & Shipping Overcharge Audit: Check every shipping charge against your contracted rates and file the refunds. Use when a small-business owner asks about this, or when the scheduled Freight & Shipping Overcharge Audit agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# Freight & Shipping Overcharge Audit

## Goal
Check every shipping charge against your contracted rates and file the refunds.

## Data sources (try in order)
- **Shopify:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (Orders, Products and Inventory exports).

## Before you start
- Confirm the business and period. Needed: Carrier invoice CSV exports (UPS/FedEx/USPS/LTL); Your contracted rate card (or published rates).
- Do all math with the OpenWorks tools (freight_audit), not in your head.

## Steps
1. Load carrier invoice lines and the rate card.
2. Call `freight_audit` (include residential fee if contracted).
3. Show overcharges and duplicates; total the recoverable amount.
4. Draft the claim submission for approval.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Claims list approved before submission
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Shipment and billing data; customer addresses only as included in carrier files.
