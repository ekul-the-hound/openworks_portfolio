---
name: hs-str-revenue-compliance
description: Short-Term Rental Revenue & Compliance Copilot (Hot Springs): Catch underpriced race weekends, fill orphan nights, close owner statements and never miss the city license. Use when a small-business owner asks about this, or when the scheduled Short-Term Rental Revenue & Compliance Copilot (Hot Springs) agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# Short-Term Rental Revenue & Compliance Copilot (Hot Springs)

## Goal
Catch underpriced race weekends, fill orphan nights, close owner statements and never miss the city license.

## Data sources (try in order)
- **QuickBooks Online:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (P&L, A/R Aging Detail, Transaction Detail exports).

## Before you start
- Confirm the business and period. Needed: Nightly rates and bookings (PMS export); Comp median rates (AirDNA/AirROI CSV or manual); PMS payouts + bank deposits; License expiration date and max occupancy.
- Do all math with the OpenWorks tools (hs_demand_calendar, hs_str_pricing_gaps, hs_str_owner_statement, hs_str_compliance, compliance_lint), not in your head.

## Steps
1. Call `hs_demand_calendar` for the period so the plan reflects Oaklawn race days and stakes, lake season, the Jan-Feb lull and holidays.
2. Call `hs_str_pricing_gaps` with rates, comps and booked nights.
3. Monthly: `hs_str_owner_statement` with payouts and deposits.
4. Call `hs_str_compliance` with the license date and listing text; fix any Fair Housing flags.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Rate changes are made by the host in the PMS
- Owner statements are reviewed before sending
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Booking data; no guest IDs or payment numbers.
