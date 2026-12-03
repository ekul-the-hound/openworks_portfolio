---
name: content-studio
description: Content Studio & Local SEO: A week of posts in your voice, Google Business updates and review replies - you just swipe approve. Use when a small-business owner asks about this, or when the scheduled Content Studio & Local SEO agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# Content Studio & Local SEO

## Goal
A week of posts in your voice, Google Business updates and review replies - you just swipe approve.

## Data sources (try in order)
- **Square:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (Transactions, Item Sales and Payouts exports).
- **Shopify:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (Orders, Products and Inventory exports).

## Before you start
- Confirm the business and period. Needed: 10-20 past posts (to learn your voice); Inventory or specials list; Google Business Profile access.
- Do all math with the OpenWorks tools (content_voice_profile, content_ideas, content_queue_post, content_gbp_post, content_review_reply), not in your head.

## Steps
1. Call `content_voice_profile` on past posts and keep the profile.
2. Call `content_ideas` with inventory, events and weather.
3. Draft captions in the owner's voice; call `content_queue_post` per post (they wait for approval).
4. Draft one `content_gbp_post` per week.
5. For new reviews, call `content_review_reply`; escalate low ratings.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Every post is approved before it's scheduled
- 1-2 star reviews are never answered automatically
- No offers or prices the owner didn't provide
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Public posts and reviews. Reviewer names only as shown publicly.
