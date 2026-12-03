---
name: hs-law-firm-trust
description: Small Law Firm Trust & Deadlines (Hot Springs): Monthly IOLTA three-way reconciliation, a deadline calendar and a first-pass conflict check. Use when a small-business owner asks about this, or when the scheduled Small Law Firm Trust & Deadlines (Hot Springs) agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# Small Law Firm Trust & Deadlines (Hot Springs)

## Goal
Monthly IOLTA three-way reconciliation, a deadline calendar and a first-pass conflict check.

## Data sources (try in order)
- **QuickBooks Online:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (P&L, A/R Aging Detail, Transaction Detail exports).
- **Stripe:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (Payouts and Invoices exports).

## Before you start
- Confirm the business and period. Needed: Bank balance; Trust ledger balance; Client ledger balances; Trigger dates and rules.
- Do all math with the OpenWorks tools (hs_demand_calendar, hs_law_trust_reconcile, hs_law_deadlines, hs_law_conflicts), not in your head.

## Steps
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_law_trust_reconcile` monthly.
3. On new matters: `hs_law_conflicts` and `hs_law_deadlines`.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Attorney reviews every reconciliation and deadline
- No trust money moved by AI
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Client names only as needed; no privileged details without a firm data policy.
