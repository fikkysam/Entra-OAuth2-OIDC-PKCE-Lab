# Microsoft Entra ID — OAuth 2.0 + OpenID Connect Authorization Code Flow with PKCE

Hands-on implementation of delegated authentication and API access using Microsoft Entra ID, Postman, Microsoft Graph, and Python-based JWT signature verification.

## Project outcome

This lab registers a single-tenant application in Microsoft Entra ID, configures Postman as a public OAuth client, completes the Authorization Code flow with PKCE, obtains tokens, calls Microsoft Graph, examines JWT claims, and verifies an ID token's RS256 signature against Microsoft's published signing keys.

## Implemented environment

- Microsoft Entra ID tenant: `fikayo.onmicrosoft.com` (single-tenant organizational directory)
- OAuth client: Postman desktop
- API: Microsoft Graph
- Local verification: Python 3.14.7, PyJWT 2.15.1, Cryptography 51.0.1
- Grant: Authorization Code with PKCE (SHA-256 / S256)
- Client type: Public client; no client secret

> Tenant and application identifiers are intentionally represented as placeholders in this repository. Do not publish live tokens, authorization codes, refresh tokens, passwords, nonce values, personal identifiers, or other secrets.

## Architecture

```mermaid
sequenceDiagram
    participant U as User
    participant P as Postman (public client)
    participant E as Microsoft Entra ID
    participant G as Microsoft Graph
    U->>P: Start OAuth 2.0 Authorization Code + PKCE
    P->>P: Generate code_verifier and S256 code_challenge
    P->>E: Authorization request + code_challenge + scopes
    E->>U: Sign-in and consent
    U->>E: Authenticate and approve requested access
    E->>P: Redirect with authorization code
    P->>E: Token request + code + code_verifier
    E->>P: ID token and access token (refresh token when issued)
    P->>G: GET /v1.0/me with Bearer access token
    G->>P: 200 OK and signed-in profile
```

## Entra application configuration

Create an app registration with:

- Name: `IAM-Lab-OAuth2-PKCE`
- Supported account type: Accounts in this organizational directory only
- Platform: Mobile and desktop applications
- Postman redirect URIs used in this lab: `https://oauth.pstmn.io/v1/browser-callback` and `https://oauth.pstmn.io/v1/callback`
- Public client flows: enabled
- Microsoft Graph delegated permission: `User.Read`
- No client secret

Postman may manage the callback field in its UI. Register the exact callback URL Postman displays. If using a different Postman callback mode, register that exact URL as an additional redirect URI.

## Postman OAuth 2.0 configuration

| Setting | Value |
|---|---|
| Grant Type | Authorization Code (With PKCE) |
| Authorization URL | `https://login.microsoftonline.com/{TENANT_ID}/oauth2/v2.0/authorize` |
| Access Token URL | `https://login.microsoftonline.com/{TENANT_ID}/oauth2/v2.0/token` |
| Client ID | `{APPLICATION_CLIENT_ID}` |
| Client Secret | Empty |
| Code Challenge Method | SHA-256 |
| Scope | `openid profile email offline_access User.Read` |
| Client Authentication | Postman's selection was **Send client credentials in body**; the client-secret field remained blank |

Replace placeholders with values from your own tenant. Do not commit the actual tenant/application identifiers if you prefer to keep them private.

## Completed exercises and observed results

### 1. App registration and delegated permission
- Registered the single-tenant application.
- Configured the Postman redirect URIs.
- Enabled public-client flows.
- Confirmed the Microsoft Graph delegated `User.Read` permission.

### 2. Authorization Code Flow with PKCE
- Configured Postman for Authorization Code with PKCE.
- Used SHA-256 to derive the code challenge from the verifier.
- Completed Microsoft Entra sign-in and consent.
- Received tokens successfully; Postman Console showed a successful token endpoint response (HTTP 200).

### 3. Microsoft Graph request
Executed:

```http
GET https://graph.microsoft.com/v1.0/me
Authorization: Bearer <ACCESS_TOKEN>
```

Observed HTTP `200 OK` and a JSON profile response for the signed-in user.

### 4. Refresh-token exercise
- Requested `offline_access` with the OIDC and Graph scopes.
- Used Postman's refresh control to renew the access token.
- Observed the token value and displayed expiration change.
- Repeated the Graph `/me` request successfully with HTTP `200 OK`.

The exercise demonstrates the refresh capability in Postman; the raw refresh token is intentionally not stored in this repository.

### 5. JWT claim inspection
Decoded the access token and ID token locally to understand their claims.

Access token claim examples examined:
- `aud`: Microsoft Graph audience
- `iss`: Microsoft Entra issuer
- `tid`: tenant identifier
- `oid`: user object identifier
- `scp`: delegated scopes
- `iat`, `nbf`, `exp`: token timing claims
- `appid`: client application identifier

ID token claim examples examined:
- `aud`: application client ID
- `iss`: Microsoft Entra issuer
- `sub`, `oid`: subject and user identifiers
- `name`, `preferred_username`: identity claims
- `iat`, `nbf`, `exp`: token timing claims
- `ver`: token version

Key distinction: the access token is intended for the API (Microsoft Graph); the ID token is intended for the client application to learn about the authenticated user. A decoded JWT payload is readable data, not proof that the token is authentic.

### 6. OpenID Connect discovery and JWKS inspection
Retrieved the tenant-specific discovery document:

```text
https://login.microsoftonline.com/{TENANT_ID}/v2.0/.well-known/openid-configuration
```

Inspected the issuer, authorization endpoint, token endpoint, and `jwks_uri`.

Retrieved the public signing keys from the published JWKS endpoint and matched the ID token header's `kid` to the corresponding RSA signing key.

### 7. Local RS256 signature and claim verification
Created a local Python verifier using PyJWT and Cryptography. The script:
- retrieves the OpenID Connect discovery metadata;
- retrieves the JWKS signing keys;
- selects the key matching the token header's `kid`;
- verifies the RS256 signature;
- validates the issuer, audience, expiration/time claims, and tenant ID.

The local run completed successfully and reported valid signature, matching key ID, issuer, audience, token lifetime, and tenant ID.

## Screenshot evidence

The companion screenshot evidence pack contains **12 selected, non-duplicate, sanitized screenshots** covering app registration, redirect URIs, delegated permissions, Postman PKCE configuration, successful sign-in, saved-token details, Microsoft Graph `/me`, refresh capability, JWT claim inspection, OIDC discovery, JWKS key identification, and local Python RS256 verification.

See [screenshots/README.md](screenshots/README.md) for the screenshot-by-screenshot guide. Download the companion `Entra-OAuth2-OIDC-PKCE-Lab-Screenshots-12-Tenant-Visible.zip` from the project handoff, extract it at the repository root, and commit the `screenshots/` folder so the images appear alongside the guide.

## Python environment

```text
Python 3.14.7
PyJWT 2.15.1
Cryptography 51.0.1
```

Install dependencies:

```bash
python -m pip install --upgrade "PyJWT[crypto]"
```

Run the verifier:

```bash
python verify_entra_id_token.py
```

The script prompts for a fresh ID token with hidden terminal input. Never hard-code a token in the script or commit token material.

## Repository structure

```text
.
├── README.md
├── verify_entra_id_token.py
├── requirements.txt
├── .gitignore
├── postman/
│   └── microsoft-graph-me.postman_collection.json
├── docs/
│   ├── architecture.md
│   └── token-claims.md
└── screenshots/
    ├── README.md
    ├── 01-app-registration-overview.png
    ├── 02-authentication-redirect-uris.png
    ├── 03-api-permissions-user-read.png
    ├── 04-postman-pkce-configuration.png
    ├── 05-microsoft-authentication-success.png
    ├── 06-postman-token-stored.png
    ├── 07-microsoft-graph-me-200-ok.png
    ├── 08-postman-token-refresh-view.png
    ├── 09-jwt-claim-inspection.png
    ├── 10-oidc-discovery-document.png
    ├── 11-jwks-key-id-match.png
    └── 12-python-rs256-verification-success.png
```

## Security and validation notes

- Treat access tokens, ID tokens, refresh tokens, authorization codes, and client credentials as sensitive.
- Do not commit real tokens, secrets, nonce values, or unredacted screenshots containing credentials or personal data.
- PKCE protects the authorization code exchange; it does not replace TLS, token validation, consent controls, MFA, or secure token storage.
- JWT decoding alone does not validate a token. Validate the signature using a trusted issuer's published signing keys and validate issuer, audience, time claims, and tenant context.
- The Python exercise demonstrates signature and selected claim validation. It is a learning exercise, not a complete production OIDC relying-party implementation. In particular, the lab did not complete nonce validation.
- The nonce configuration attempt was not completed and is deliberately not presented as a completed result.

## References

- [Microsoft identity platform — OAuth 2.0 authorization code flow](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow)
- [Microsoft identity platform — OpenID Connect](https://learn.microsoft.com/entra/identity-platform/v2-protocols-oidc)
- [Microsoft identity platform — Access tokens](https://learn.microsoft.com/entra/identity-platform/access-tokens)
- [Microsoft identity platform — ID tokens](https://learn.microsoft.com/entra/identity-platform/id-tokens)
- [Microsoft identity platform — Signing key rollover](https://learn.microsoft.com/entra/identity-platform/signing-key-rollover)
- [Microsoft Graph — Get the current user](https://learn.microsoft.com/graph/api/user-get)

## Project status

**Documented endpoint:** successful Microsoft Entra Authorization Code with PKCE token acquisition, Microsoft Graph profile retrieval, refresh-token renewal exercise, JWT claim inspection, JWKS key identification, and local RS256 signature/claim verification.
