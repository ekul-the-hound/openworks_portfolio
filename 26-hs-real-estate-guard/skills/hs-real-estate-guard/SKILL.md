---
name: hs-real-estate-guard
description: Real Estate Deadlines & Fair Housing Guard (Hot Springs): Never miss a contract deadline, and catch risky listing language before it goes live. Use when a small-business owner asks about this, or when the scheduled Real Estate Deadlines & Fair Housing Guard (Hot Springs) agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# Real Estate Deadlines & Fair Housing Guard (Hot Springs)

## Goal
Never miss a contract deadline, and catch risky listing language before it goes live.

## Data sources (try in order)
- **QuickBooks Online:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (P&L, A/R Aging Detail, Transaction Detail exports).

## Before you start
- Confirm the business and period. Needed: Contract dates and terms; Your listings' DOM + area DOM; Listing drafts; Rent roll (managers).
- Do all math with the OpenWorks tools (hs_demand_calendar, hs_realestate_deadlines, hs_realestate_listing_check, compliance_lint), not in your head.

## Steps
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_realestate_deadlines` daily.
3. Run every listing through `hs_realestate_listing_check` before publishing.
4. Flag listings with DOM > 1.5x median for a price conversation.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Listings published by the agent after review
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Client contact data stays in the CRM.
