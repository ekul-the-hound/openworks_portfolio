# Connect Your Systems: QuickBooks, Square, Shopify, Stripe

**Do this once per business, about 10–30 minutes. Every workflow then reads from the same connections.**

**Contents:** [How it fits together](#how-it-fits-together) · [5-minute setup](#5-minute-setup) · [QuickBooks Online](#quickbooks-online) · [Square](#square) · [Shopify](#shopify) · [Stripe](#stripe) · [Other systems](#other-systems-toast-clover-xero-jobber-mindbody) · [Check it](#check-it) · [Security rules](#security-rules) · [Troubleshooting](#troubleshooting)

---

## How it fits together

Every workflow gets its data through one of three routes and uses the first that works:

| Route | What it is | Setup | Best for |
|---|---|---|---|
| **A. Official connector** | The vendor's own plugin inside ChatGPT or Claude (Intuit QuickBooks, Square, Shopify) | 2 min, sign in and click Allow | Working in a chat with the owner |
| **B. Live API** (this kit, `live_pull`) | Read-only connectors in `openworks/platform/live.py`, using keys from your private `.env` | 10–20 min per system | Scheduled runs, Workspace Agents, anything when no chat is open |
| **C. CSV export** | Download a report and save it in a folder | 3 min | Always works; any system |

Two files hold the setup. **Both live outside the repo**, in `%USERPROFILE%\openworks-data\`:

| File | Holds | Contains secrets? |
|---|---|---|
| `connections.json` | which system you use, the route order, CSV paths, location IDs | **No** |
| `.env` | API keys and tokens for Route B | **Yes**: never commit, never paste into chat |

---

## 5-minute setup

```powershell
# 1. private folder for your settings and data
mkdir $env:USERPROFILE\openworks-data, $env:USERPROFILE\openworks-data\exports -Force
setx OPENWORKS_DATA "$env:USERPROFILE\openworks-data"

# 2. connection map (no secrets)
copy D:\openworks\connections.example.json $env:USERPROFILE\openworks-data\connections.json

# 3. secrets file (only if you'll use Route B)
copy D:\openworks\env.example $env:USERPROFILE\openworks-data\.env
notepad $env:USERPROFILE\openworks-data\.env

# 4. close and reopen PowerShell (so OPENWORKS_DATA is picked up), then check
cd D:\openworks; .\.venv\Scripts\Activate.ps1
python -c "from openworks.platform import live, envfile; envfile.load(); import json; print(json.dumps(live.status(), indent=2))"
```

The last command lists which systems are ready, by variable name only. It never prints a key.

Then open `connections.json` and set each `provider` to what the business actually uses. Delete any blocks they don't use.

---

## QuickBooks Online

### Route A: official connector (recommended)
- **ChatGPT:** **Plugins** → search **Intuit QuickBooks** → **Connect** → sign in to Intuit → choose the company → **Allow**. U.S. QuickBooks Online only.
- **Claude:** **Settings → Connectors → QuickBooks → Connect** → sign in → **Allow**.

### Route B: live API
You create a free Intuit developer app once. The business owner approves it once, and the kit then refreshes access on its own.

1. Go to **developer.intuit.com** → sign in → **Dashboard → Create an app** → *QuickBooks Online and Payments*.
2. Scope: **Accounting** (`com.intuit.quickbooks.accounting`).
3. **Keys & credentials**: copy the **Client ID** and **Client Secret**. Use *Development* keys with a sandbox company first. *Production* keys require Intuit's app questionnaire.
4. Open the **OAuth 2.0 Playground** (in the Intuit developer menu) → choose your app → scope Accounting → **Get authorization code** → the owner signs in and picks their company → **Get tokens**.
5. Copy the **Refresh token** and the **Realm ID** (company ID).
6. In `.env`:
   ```
   QBO_CLIENT_ID=...
   QBO_CLIENT_SECRET=...
   QBO_REFRESH_TOKEN=...
   QBO_REALM_ID=...
   QBO_ENV=production          # or sandbox
   ```
7. Test: in chat, *"live_pull quickbooks open_invoices"*.

What it reads: `open_invoices`, `bills`, `deposits`, `transactions` (expenses). It runs **SELECT queries only**; anything else is blocked in code.
Intuit rotates refresh tokens. The kit saves the newest one in `openworks-data\secrets\qbo_refresh_token`, so you don't have to update `.env` again.

### Route C: CSV
QuickBooks → **Reports** → search **A/R Aging Detail** (collections), **Profit and Loss** (summaries), **Transaction Detail by Account** (bookkeeping) → set dates → **Export** icon → **Export to CSV/Excel** → save to `openworks-data\exports\`.

---

## Square

### Route A: official connector
Add a custom connector in ChatGPT or Claude with URL **`https://mcp.squareup.com/mcp`** → **Sign in with Square** → approve **read** permissions only.

### Route B: live API
1. Go to **developer.squareup.com** → sign in with the business's Square account → **Applications → +** (create app).
2. Open the app → **Credentials** → switch to **Production** → copy the **Production access token**.
   - This is a personal access token for **this** Square account. It has broad permissions, but the kit only uses read endpoints, and anything else is blocked in code. For client businesses you don't own, prefer Route A.
3. In `.env`:
   ```
   SQUARE_ACCESS_TOKEN=...
   SQUARE_ENV=production
   ```
4. Find location IDs: *"live_pull square locations"*. Put them in `connections.json → pos_payments.location_ids`.
5. Test: *"live_pull square daily_sales from 2026-11-01 to 2026-11-07"*.

What it reads: `daily_sales` (cash vs card per location per day), `payouts` (bank deposits), `item_sales` (units and sales per item per day), `locations`.

### Route C: CSV
Square Dashboard → **Transactions** → dates → **Export → Transactions CSV**. Items: **Reports → Item sales → Export**. Deposits: **Balance → Transfers → Export**.

---

## Shopify

### Route A: official connector
**ChatGPT:** **Plugins → Shopify → Connect**. **Claude:** **Connectors → Shopify**. Then in Shopify admin, review and approve the access level (read-only is enough).

### Route B: live API (custom app for your own store)
1. Shopify admin → **Settings → Apps and sales channels → Develop apps** → **Create an app** (name: OpenWorks).
   - If you don't see *Develop apps*, Shopify has moved custom apps to its **Dev Dashboard**. Create the app there with the same scopes.
2. **Configure Admin API scopes**: `read_orders`, `read_products`, `read_inventory` (add `read_customers` only if a workflow needs it). Nothing that writes.
3. **Install app** → **Reveal token once** → copy the **Admin API access token**.
4. In `.env`:
   ```
   SHOPIFY_SHOP=your-store.myshopify.com
   SHOPIFY_ACCESS_TOKEN=...
   ```
5. Test: *"live_pull shopify order_lines from 2026-11-01 to 2026-11-30"*.

What it reads: `order_lines` (date, order, SKU, qty, price) and `inventory` (SKU, on hand, price) through GraphQL **queries only**. Mutations are blocked in code.

### Route C: CSV
Shopify admin → **Orders → Export** → *All orders* → CSV. **Products → Export** for products and inventory.

---

## Stripe

### Route A: official connector
If your ChatGPT or Claude workspace offers a **Stripe** connector, connect it with read access.

### Route B: live API (restricted read-only key)
1. Stripe Dashboard → **Developers → API keys → Create restricted key**.
2. Set **Read** on **Payouts**, **Invoices**, **Balance** (balance transactions) and **Customers**. Leave everything else as **None**.
3. Copy the key (it starts with `rk_live_`). In `.env`:
   ```
   STRIPE_API_KEY=rk_live_...
   ```
   The kit prints a warning if you use a full secret key (`sk_live_`).
4. Test: *"live_pull stripe open_invoices"*.

What it reads: `open_invoices` (with each invoice's hosted pay link, used by collections reminders), `payouts`, `fees`.

### Route C: CSV
Stripe Dashboard → **Invoices** (or **Balance → Payouts**) → filter → **Export** → CSV.

---

## Other systems (Toast, Clover, Xero, Jobber, Mindbody...)
Use **Route C**. Export the report that has the same information (sales by day, invoices, payouts, item sales), save it to `openworks-data\exports\`, and add the path under `other_systems.exports` in `connections.json`. Tell the AI which file to use. Each workflow guide's **Input format** section lists the fields it needs.

## Check it
In ChatGPT or Claude with the plugin on:
- *"Run connections_status"* shows which provider each slot uses and the route order.
- *"Run live_status"* shows which live connectors have keys set (names only, never values).
- *"live_pull square locations"* is a quick read test.

## Security rules
- `.env` and `connections.json` stay in `%USERPROFILE%\openworks-data\`, never in the repo. The repo's `.gitignore` also blocks `.env`.
- Never paste a key into a chat. If a key leaks, revoke it in that vendor's dashboard and make a new one.
- Use **read-only** permissions everywhere: restricted Stripe key, Shopify `read_*` scopes, Square read permissions through Route A, and QuickBooks **draft-only** writes enforced by the kit.
- Writes to any system always go through the owner's approval queue.

## Troubleshooting
| Problem | Fix |
|---|---|
| `Missing environment variables: …` | Add them to `openworks-data\.env`, or set `OPENWORKS_ENV_FILE` to the file's path, then restart the server or chat. |
| QuickBooks `HTTP 401` / `invalid_grant` | The refresh token expired or was revoked. Repeat steps 4–5 (OAuth Playground) and delete `openworks-data\secrets\qbo_refresh_token`. |
| Square `HTTP 401` | Wrong environment: a sandbox token with `SQUARE_ENV=production`, or the reverse. |
| Square `HTTP 400` mentioning version | Set `SQUARE_VERSION` to a current API version date from Square's changelog. |
| Shopify `HTTP 403` / access denied | The app is missing a `read_*` scope. Add it, reinstall the app and use the new token. |
| Shopify API version error | Set `SHOPIFY_API_VERSION` to a currently supported version (Shopify retires old versions quarterly). |
| Stripe `permission` error | Edit the restricted key and give it **Read** on that resource. |

## Local events (Hot Springs workflows)
Copy `local-events.example.csv` to `%USERPROFILE%\openworks-data\local-events.csv` and add dates the built-in calendar doesn't know, using columns `date,name,multiplier`. A multiplier of 1.3 means 30% busier than normal. Oaklawn's 2026–27 meet and stakes, lake season, the Jan–Feb lull and major holidays are built in.

> **Tested vs. not yet tested:** the live connectors are tested in `tests/test_live_auth_pilot.py` against recorded-format API responses (pagination, token refresh, read-only blocks, normalization). They have **not** been run against real QuickBooks, Square, Shopify or Stripe accounts yet. Do your first live pull with a sandbox or test account.
