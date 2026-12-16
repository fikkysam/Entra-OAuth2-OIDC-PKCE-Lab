# Screenshot evidence

## Evidence index

1. [01-app-registration-overview.png](01-app-registration-overview.png) — Microsoft Entra app registration overview. The tenant domain **fikayo.onmicrosoft.com**, application (client) ID, and directory (tenant) ID are shown as non-secret configuration identifiers. The personal account label and object ID are not shown.
2. [02-authentication-redirect-uris.png](02-authentication-redirect-uris.png) — Authentication page showing the Mobile and desktop applications platform and the Postman callback URI. The tenant domain **fikayo.onmicrosoft.com** is explicitly identified in the screenshot; the personal account label remains masked.
3. [03-api-permissions-user-read.png](03-api-permissions-user-read.png) — Microsoft Graph delegated `User.Read` permission and tenant-level consent configuration. The tenant domain **fikayo.onmicrosoft.com** is explicitly identified; the personal account label remains masked.
4. [04-postman-pkce-configuration.png](04-postman-pkce-configuration.png) — Postman Authorization Code (With PKCE) configuration, showing the grant type, SHA-256 challenge method, callback URL, requested scopes, authorization/token endpoints, client ID, and blank client-secret field. These are useful non-secret configuration details.
5. [05-microsoft-authentication-success.png](05-microsoft-authentication-success.png) — Microsoft authentication callback confirmation showing “Your call is authenticated”. No authorization-code URL is included.
6. [06-postman-token-stored.png](06-postman-token-stored.png) — Postman's Manage Access Tokens detail view. The token name and Access Token field label remain visible; only the actual bearer-token value is hidden.
7. [07-microsoft-graph-me-200-ok.png](07-microsoft-graph-me-200-ok.png) — `GET https://graph.microsoft.com/v1.0/me` with **200 OK**, request configuration, authorization/token endpoints, client ID, and the Graph JSON response structure. JSON keys, null fields, and non-personal values remain visible; phone number and personal profile identifiers are masked.
8. [08-postman-token-refresh-view.png](08-postman-token-refresh-view.png) — Postman Current Token view showing token name, Access token type, expiry/Refresh control, and Auto-refresh Token setting. Only the actual token value is hidden.
9. [09-jwt-claim-inspection.png](09-jwt-claim-inspection.png) — Decoded JWT payload showing issuer/tenant identifier, timestamps, authentication-context flags, application display name, application ID, and token-type claims. The encoded JWT and opaque authentication data are excluded; personal name and IP values are masked.
10. [10-oidc-discovery-document.png](10-oidc-discovery-document.png) — OpenID Connect discovery metadata showing issuer, authorization/token endpoints, JWKS URI, supported scopes/response types, and RS256 signing algorithm. This metadata identifies the Entra authority used for the lab.
11. [11-jwks-key-id-match.png](11-jwks-key-id-match.png) — The matching Microsoft JWKS RSA key entry, including `kty`, `use`, `kid`, public modulus `n`, exponent `e`, certificate data `x5c`, and issuer metadata. JWKS contains public signing-key material, not a secret.
12. [12-python-rs256-verification-success.png](12-python-rs256-verification-success.png) — Local Python verifier output showing the matching key ID and successful RS256 signature, issuer, audience, token-lifetime, and tenant checks. The script accepts token input without echoing it and does not print the token.

## Interpretation

The evidence demonstrates the completed lab in the **fikayo.onmicrosoft.com** Microsoft Entra tenant: app registration, OAuth 2.0 Authorization Code with PKCE, delegated Microsoft Graph access, Postman token-refresh exercise, JWT claim inspection, OIDC discovery, JWKS key identification, and local RS256 signature/selected-claim validation.

The tenant domain, tenant ID, application/client ID, callback URLs, OAuth endpoints, scopes, permission names, and public JWKS values are retained because they are non-secret technical configuration that helps reviewers identify the tenant and understand how the lab was configured. The application and tenant IDs identify resources; they are not passwords or client secrets.

The documented lab ends after successful local RS256 signature and selected-claim verification. OIDC nonce validation was explored afterward but was **not completed** and is not represented as a finished result.

## What is intentionally redacted

Only values that should not be published are obscured: bearer/access-token values, ID/refresh-token contents, authorization codes, personal account labels, personal profile values, user object ID, IP address, and opaque/session-specific authentication metadata. **The tenant domain `fikayo.onmicrosoft.com` is deliberately visible**, along with non-secret application/tenant identifiers, issuer and endpoint URLs, redirect URIs, scope strings, permission names, public JWKS values, and non-secret configuration.
