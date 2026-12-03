---
name: competitor-pricing
description: Competitor Price Benchmark: See where your prices sit against nearby competitors and get capped, margin-safe suggestions. Use when a small-business owner asks about this, or when the scheduled Competitor Price Benchmark agent runs.
metadata:
  kit: openworks-workflow-kit
  version: "1.1.0"
---

# Competitor Price Benchmark

## Goal
See where your prices sit against nearby competitors and get capped, margin-safe suggestions.

## Data sources (try in order)
- **Square:** if its official connector is available in this chat, use it. Otherwise, if `live_status` shows it configured, use `live_pull`. Otherwise ask for CSV exports (Transactions, Item Sales and Payouts exports).

## Before you start
- Confirm the business and period. Needed: Your price list and unit costs; 3-6 competitors (the skill researches their public menus/prices).
- Do all math with the OpenWorks tools (pricing_grid, pricing_suggestions), not in your head.

## Steps
1. Research competitor public prices; record source and date for each.
2. Call `pricing_grid` then `pricing_suggestions`.
3. Present the grid and suggestions with sources. Owner decides.

## Output format
1. One-sentence answer first.
2. A short table of the key numbers.
3. Items waiting for approval, if any.
4. The one number to measure next week.

## Rules
- Owner approves every price change
- Never send messages, move money, post publicly or change prices/budgets yourself. Queue for approval.
- Never ask for or store passwords, API tokens, card or bank numbers.
- If data is thin, say so instead of guessing.
- Data handling: Public competitor prices; your costs stay private.
