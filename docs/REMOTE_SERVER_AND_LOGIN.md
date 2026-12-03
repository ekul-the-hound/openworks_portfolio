# Remote Server & Login (OAuth)

You need this to use OpenWorks from **ChatGPT on the web** (ChatGPT Business workspaces) or as a **remote connector in Claude**. Desktop use (ChatGPT desktop app, Claude Desktop, Claude Code) runs the server locally and needs none of this.

**How long:** about 30–45 minutes the first time.
**What you end up with:** a public `https://…/mcp` address. Anyone who connects is sent to a real sign-in page. Only people you allow get in, and only the owner can approve actions.

---

## How the login works

```
ChatGPT / Claude ──(1) "who are you?"──────────────▶ your identity provider (Auth0, Entra, Okta...)
        │                                             signs the user in, issues a token
        └──(2) calls tools with the token──▶ OpenWorks server checks the token on every request
```

- OpenWorks never sees or stores passwords. It only checks the token's signature, issuer, audience, expiry and permissions (`openworks/platform/auth.py`).
- ChatGPT and Claude find your sign-in page on their own. The server publishes standard OAuth metadata at `/.well-known/oauth-protected-resource`.
- There are two permissions:

| Permission (scope) | Who gets it | Lets them |
|---|---|---|
| `openworks:read` | owner + staff | use every workflow tool and queue drafts for approval |
| `openworks:approve` | **owner only** | approve or reject queued messages, posts and payments (`decide_approval`) |

- **Safety switch:** the server refuses to listen on a public address unless login is turned on (`OPENWORKS_AUTH_MODE=oauth` or `token`).

---

## Option A: quick private test (10 minutes, token mode)

Use this to try ChatGPT/Claude against your server with demo data. **Not for real business data.**

1. Generate a long random token in PowerShell:
   ```powershell
   -join ((48..57)+(65..90)+(97..122) | Get-Random -Count 48 | % {[char]$_})
   ```
2. Start the server with login:
   ```powershell
   cd D:\openworks; .\.venv\Scripts\Activate.ps1
   $env:OPENWORKS_AUTH_MODE="token"; $env:OPENWORKS_DEV_TOKEN="<paste token>"
   python -m openworks.server --http --port 8000
   ```
3. In a second window, open a tunnel. The command prints an `https://….trycloudflare.com` address:
   ```powershell
   winget install Cloudflare.cloudflared      # first time only
   cloudflared tunnel --url http://localhost:8000
   ```
4. In ChatGPT: **Settings → Apps → Advanced settings → Developer mode ON**. Then **Create app**:
   - URL: `https://<tunnel>.trycloudflare.com/mcp`
   - Authentication: bearer token / API key, and paste your token. If that option isn't offered, use Option B.
5. Stop the tunnel (Ctrl+C) when you're done. The address dies with it.

---

## Option B: real login with Auth0 (production)

Auth0's free tier is enough to start. Microsoft Entra ID, Okta, WorkOS, Stytch and Keycloak work the same way: anything that issues JWT access tokens with a JWKS endpoint. Menu names below are Auth0's at the time of writing and may move.

### 1. Host the server at a stable HTTPS address
Pick one:
- **Your own PC + Cloudflare named tunnel** (free, needs a domain on Cloudflare):
  ```powershell
  cloudflared tunnel login
  cloudflared tunnel create openworks
  cloudflared tunnel route dns openworks openworks.yourdomain.com
  cloudflared tunnel run --url http://localhost:8000 openworks
  ```
- **A cloud host that runs Docker** (Render, Railway, Fly.io, Azure Container Apps, etc.): deploy this repo's `Dockerfile`, attach a persistent disk at `/data`, and set the environment variables from step 3.

Your public MCP address is then `https://openworks.yourdomain.com/mcp`. Call it `PUBLIC_URL` below.

### 2. Set up Auth0
1. Create a tenant at auth0.com. Note the domain, e.g. `your-tenant.us.auth0.com`.
2. **Applications → APIs → Create API**
   - Name: `OpenWorks`
   - Identifier: your `PUBLIC_URL` exactly, e.g. `https://openworks.yourdomain.com/mcp` (this becomes the token's audience)
   - Signing algorithm: RS256
3. In that API, go to **Permissions** and add `openworks:read` and `openworks:approve`.
4. In that API, go to **Settings → RBAC**: turn on **Enable RBAC** and **Add Permissions in the Access Token**.
5. **User Management → Roles**: create `Owner` (both permissions) and `Staff` (`openworks:read` only). Assign people to the roles.
6. Let ChatGPT and Claude register themselves as login clients: **Settings → Advanced → enable Dynamic Client Registration** (OIDC Dynamic Application Registration). Then set a default audience under **Settings → General → API Authorization Settings → Default Audience** = your `PUBLIC_URL`.
   - If you'd rather not allow dynamic registration, create a Regular Web Application for each client and enter its client ID/secret in ChatGPT/Claude when they ask.
7. **Security → Attack Protection**: turn on brute-force protection. Turn on MFA for the Owner role.

### 3. Start OpenWorks with login on
Put these in `%USERPROFILE%\openworks-data\.env` (or your host's secret settings):
```
OPENWORKS_AUTH_MODE=oauth
OPENWORKS_PUBLIC_URL=https://openworks.yourdomain.com/mcp
OPENWORKS_OAUTH_ISSUER=https://your-tenant.us.auth0.com/
OPENWORKS_OAUTH_AUDIENCE=https://openworks.yourdomain.com/mcp
# OPENWORKS_OAUTH_JWKS_URL defaults to {issuer}.well-known/jwks.json
```
Then:
```powershell
python -m openworks.server --http --host 127.0.0.1 --port 8000     # behind the Cloudflare tunnel
```
If anything is missing, the server stops at startup with a message naming the variable. It won't start half-configured.

### 4. Check it
```powershell
curl.exe -i https://openworks.yourdomain.com/mcp -X POST -H "Content-Type: application/json" -d "{}"
```
You should get **401 Unauthorized** with a `WWW-Authenticate` header pointing to the resource metadata. That means login is enforced.

### 5. Connect ChatGPT (Business workspace)
1. A workspace admin turns on developer mode: **Workspace settings → Permissions & roles → Developer mode / custom MCP**. Then, for yourself: **Settings → Apps → Advanced settings → Developer mode**.
2. **Plugins → + → Add custom MCP server → Create as a plugin**. URL: `PUBLIC_URL`, authentication: **OAuth**.
3. ChatGPT sends you to the Auth0 sign-in. Log in as an Owner and accept the permissions.
4. Optional: package it with the skills. Copy `dist/chatgpt-plugin/mcp.remote.example.json` over `mcp.json`, fill in your URLs, then **Plugins → Personal → ⋯ → Publish** to the workspace roles that should have it.

### 6. Connect Claude
**Settings → Connectors → Add custom connector**. Paste `PUBLIC_URL`, then sign in with Auth0 when prompted.

---

## Day-to-day security checklist
- [ ] Only the owner has `openworks:approve`.
- [ ] MFA is on for the owner.
- [ ] `.env` lives outside the repo and isn't committed (`.gitignore` already excludes it).
- [ ] Stripe uses a **restricted** read-only key. QuickBooks/Square/Shopify use read scopes.
- [ ] Remove people from the Auth0 role when they leave. Their access stops at their next token refresh.
- [ ] Back up `/data/openworks.db`. It holds the approval history and audit log.

## Troubleshooting
| Symptom | Fix |
|---|---|
| Server exits: "auth is misconfigured: missing …" | Set the variable it names in `.env`. |
| "Refusing to listen on a public address without login" | Set `OPENWORKS_AUTH_MODE`, or bind to `127.0.0.1` and put a tunnel or proxy in front. |
| ChatGPT/Claude login loop or "invalid audience" | The Auth0 API Identifier, `OPENWORKS_OAUTH_AUDIENCE` and `OPENWORKS_PUBLIC_URL` must match exactly, including `/mcp` and with no trailing slash. |
| Signed in, but every call gets 401 | The token has no `openworks:read`. Turn on RBAC + "Add Permissions in the Access Token" and assign a role. |
| `decide_approval` says no permission | That user lacks `openworks:approve`. This is intended for staff. |
| Issuer error | `OPENWORKS_OAUTH_ISSUER` must match the token's `iss` exactly. Auth0 includes the trailing `/`. |

Tested in this repo: `tests/test_live_auth_pilot.py` checks the token rules (wrong audience, wrong issuer, expired token and missing permission are all rejected) and starts a real HTTP server to confirm that unauthenticated requests get 401. It has not been tested against a live Auth0 tenant or ChatGPT's OAuth client. Do one end-to-end sign-in before relying on it.
