---
name: connect-business-systems
description: Set up the OpenWorks kit for a business - pick QuickBooks, Square or Shopify connections (official connector, kit adapter or CSV), check eligibility and confirm approval rules. Use right after installing the plugin or when a workflow says a system isn't connected.
metadata:
  kit: openworks-workflow-kit
---

# Connect business systems

1. Ask what the business uses for **accounting** (QuickBooks Online, Xero, spreadsheet), **POS/payments** (Square, Toast, Clover) and **online store** (Shopify, Square Online, none).
2. Call `connections_status` (which system each slot uses) and `live_status` (which live API keys are set).
3. For each system, recommend the **official connector first**:
   - QuickBooks Online: ChatGPT → Plugins → search "Intuit QuickBooks" → Connect (U.S. only). Claude → Connectors → QuickBooks.
   - Square: remote MCP `https://mcp.squareup.com/mcp`, sign in with Square. Ask for read access only.
   - Shopify: install the Shopify plugin/connector; the owner approves the access level in Shopify admin.
   - Stripe: a Stripe connector if offered; otherwise a restricted read-only key (rk_live_...) for the live API.
4. For scheduled runs without a chat open, use the **live API**: keys go in the private `.env` file (never in chat) - walk the owner through 00-connect-your-systems/OWNER_GUIDE.md. Test with `live_pull`.
5. Otherwise use **CSV exports**. Tell the owner exactly which reports to export (see `connections_status` → adapters → csv) and where to save them (`connections.json` → csv paths).
6. Help them fill `connections.json` (copied from `connections.example.json`). **Never** put passwords, tokens or account numbers in it.
7. Confirm the approval rules: nothing is sent, posted, paid or changed without the owner's approval.
8. Optional: call `check_eligibility` for the OpenWorks program (independent U.S. business; not SaaS, VC- or PE-backed).
