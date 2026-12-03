"""Login for the remote (HTTP) server.

The OpenWorks server is an OAuth 2.1 *resource server*: it doesn't store passwords. A standard
identity provider (Auth0, Okta, Microsoft Entra ID, WorkOS, Stytch, Keycloak...) signs users in and
issues JWT access tokens; this module verifies them on every request. ChatGPT and Claude find the
provider automatically through the protected-resource metadata the MCP SDK publishes at
/.well-known/oauth-protected-resource.

Modes (env OPENWORKS_AUTH_MODE):
  oauth  - production. Verify JWTs against the provider's JWKS (RS256/ES256).
  token  - quick private testing through a tunnel: one long random bearer token (OPENWORKS_DEV_TOKEN).
  none   - stdio / localhost only. The HTTP server refuses to listen on a public interface in this mode.

Scopes:
  openworks:read     - every read-only tool
  openworks:approve  - decide_approval (approve/reject queued actions). Give this only to the owner.
"""
import hmac
import os
import time
from dataclasses import dataclass

from mcp.server.auth.provider import AccessToken
from mcp.server.auth.settings import AuthSettings

READ_SCOPE = "openworks:read"
APPROVE_SCOPE = "openworks:approve"


@dataclass
class AuthConfig:
    mode: str = "none"
    issuer: str = ""            # e.g. https://YOUR-TENANT.us.auth0.com/
    audience: str = ""          # the API identifier / resource URL, e.g. https://openworks.example.com/mcp
    jwks_url: str = ""          # defaults to {issuer}.well-known/jwks.json
    resource_url: str = ""      # public URL of this server's /mcp endpoint
    dev_token: str = ""
    algorithms: tuple = ("RS256", "ES256")

    @classmethod
    def from_env(cls):
        issuer = os.environ.get("OPENWORKS_OAUTH_ISSUER", "")
        return cls(
            mode=os.environ.get("OPENWORKS_AUTH_MODE", "none").lower(),
            issuer=issuer,
            audience=os.environ.get("OPENWORKS_OAUTH_AUDIENCE", ""),
            jwks_url=os.environ.get("OPENWORKS_OAUTH_JWKS_URL", "") or (issuer.rstrip("/") + "/.well-known/jwks.json" if issuer else ""),
            resource_url=os.environ.get("OPENWORKS_PUBLIC_URL", ""),
            dev_token=os.environ.get("OPENWORKS_DEV_TOKEN", ""),
        )

    def problems(self):
        p = []
        if self.mode not in ("none", "token", "oauth"):
            p.append(f"unknown OPENWORKS_AUTH_MODE '{self.mode}'")
        if self.mode == "oauth":
            env = {"issuer": "OPENWORKS_OAUTH_ISSUER", "audience": "OPENWORKS_OAUTH_AUDIENCE", "resource_url": "OPENWORKS_PUBLIC_URL"}
            for k, var in env.items():
                if not getattr(self, k):
                    p.append(f"missing {var}")
        if self.mode == "token" and len(self.dev_token) < 32:
            p.append("OPENWORKS_DEV_TOKEN must be at least 32 random characters")
        return p


class JWTVerifier:
    """Verifies provider-issued JWT access tokens (signature, issuer, audience, expiry, scopes)."""

    def __init__(self, cfg: AuthConfig, jwk_client=None):
        import jwt  # pyjwt (installed with mcp)
        self.jwt = jwt
        self.cfg = cfg
        self.jwks = jwk_client or jwt.PyJWKClient(cfg.jwks_url, cache_keys=True, lifespan=3600)

    async def verify_token(self, token: str) -> AccessToken | None:
        try:
            key = self.jwks.get_signing_key_from_jwt(token).key
            claims = self.jwt.decode(token, key, algorithms=list(self.cfg.algorithms), audience=self.cfg.audience,
                                     issuer=self.cfg.issuer, options={"require": ["exp", "iss", "aud"]})
        except Exception:
            return None
        scopes = claims.get("scope", "").split() or claims.get("scp", []) or claims.get("permissions", [])
        if READ_SCOPE not in scopes:
            return None
        aud = claims["aud"]
        resource = self.cfg.audience if isinstance(aud, list) and self.cfg.audience in aud else aud
        return AccessToken(token=token, client_id=str(claims.get("azp") or claims.get("client_id") or ""),
                           scopes=list(scopes), expires_at=int(claims["exp"]), resource=resource,
                           subject=claims.get("sub"), claims=claims)


class DevTokenVerifier:
    """One shared secret for private testing. Constant-time compare. Not for real business data."""

    def __init__(self, token: str):
        self.token = token

    async def verify_token(self, token: str) -> AccessToken | None:
        if self.token and hmac.compare_digest(token, self.token):
            return AccessToken(token=token, client_id="dev", scopes=[READ_SCOPE, APPROVE_SCOPE],
                               expires_at=int(time.time()) + 3600, subject="dev")
        return None


def server_auth(cfg: AuthConfig | None = None):
    """Returns (token_verifier, AuthSettings) for MCPServer, or (None, None) when auth is off."""
    cfg = cfg or AuthConfig.from_env()
    if cfg.mode == "none":
        return None, None
    probs = cfg.problems()
    if probs:
        raise SystemExit("OpenWorks auth is misconfigured: " + "; ".join(probs))
    if cfg.mode == "token":
        public = cfg.resource_url or "http://localhost:8000/mcp"
        return DevTokenVerifier(cfg.dev_token), AuthSettings(issuer_url=public.rsplit("/mcp", 1)[0] or public,
                                                             resource_server_url=public, required_scopes=[READ_SCOPE])
    return JWTVerifier(cfg), AuthSettings(issuer_url=cfg.issuer, resource_server_url=cfg.resource_url,
                                          required_scopes=[READ_SCOPE], validate_token_resource=False)


def has_scope(scope: str) -> bool:
    """True over stdio (local, single user) or when the caller's token carries the scope."""
    try:
        from mcp.server.auth.middleware.auth_context import get_access_token
        tok = get_access_token()
    except Exception:
        tok = None
    if tok is None:
        return os.environ.get("OPENWORKS_AUTH_MODE", "none").lower() == "none"
    return scope in tok.scopes


def safe_to_bind(host: str, mode: str) -> bool:
    """Never expose an unauthenticated server beyond this machine."""
    return mode != "none" or host in ("127.0.0.1", "localhost", "::1")
