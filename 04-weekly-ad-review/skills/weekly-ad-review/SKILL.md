---
name: weekly-ad-review
description: Weekly Ad Review: A plain-English answer every Monday: is my ad money working, and should I move any of it? Use when a small-business owner asks about this, or when the scheduled Weekly Ad Review agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# Weekly Ad Review

## Goal
A plain-English answer every Monday: is my ad money working, and should I move any of it?

## Data sources (try in order)
- **Square:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (Transactions, Item Sales and Payouts exports).
- **Shopify:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (Orders, Products and Inventory exports).

## Before you start
- Confirm the business and period. Needed: Ad platform reports (Meta, Google Ads, TikTok - export or connector); Sales by week (Square/Shopify/QuickBooks).
- Do all math with the OpenWorks tools (ads_weekly_review, ads_ab_test, ads_sample_size), not in your head.

## Steps
1. Pull last week's spend, clicks and conversions per campaign plus actual sales.
2. Call `ads_weekly_review` with campaigns, current spend and weekly budget.
3. If thin_data lists campaigns, say so plainly and keep their spend flat.
4. Write a 5-line brief: spend, sales, best/worst campaign, recommendation, what to test next.
5. For A/B tests, call `ads_sample_size` before starting and `ads_ab_test` before declaring a winner.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- No budget changes without one-click owner approval
- Spend moves capped at +/-20% per week
- If data is thin, the answer is 'not enough data yet' - no moves
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Campaign metrics and aggregate sales. No customer-level data needed.
