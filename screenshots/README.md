# Screenshot evidence

## Evidence index

1. [01-app-registration-overview.png](01-app-registration-overview.png) — Microsoft Entra app registration overview. The application (client) ID and directory (tenant) ID are intentionally visible because they are non-secret configuration identifiers required to identify the application and authority. Only the user's directory object ID and signed-in account label are masked.
2. [02-authentication-redirect-uris.png](02-authentication-redirect-uris.png) — Authentication page showing the Mobile and desktop applications platform and both Postman callback URIs: `https://oauth.pstmn.io/v1/browser-callback` and `https://oauth.pstmn.io/v1/callback`. The app/tenant breadcrumb remains visible; only the signed-in account label is masked.
3. [03-api-permissions-user-read.png](03-api-permissions-user-read.png) — Microsoft Graph delegated `User.Read` permission, its description, and the tenant admin-consent control. Permission names and consent configuration remain visible; only the signed-in account label is masked.
4. [04-postman-pkce-configuration.png](04-postman-pkce-configuration.png) — Postman Authorization Code (With PKCE) configuration. The authorization URL, token URL, client ID, callback URL, SHA-256 challenge method, scope string, and blank client-secret field remain visible. The client ID and endpoint URLs are configuration identifiers, not secrets. The local workspace label is masked.
5. [05-microsoft-authentication-success.png](05-microsoft-authentication-success.png) — Microsoft authentication callback confirmation showing “Your call is authenticated”. No authorization-code URL is included.
6. [06-postman-token-stored.png](06-postman-token-stored.png) — Postman Manage Access Tokens detail view. The token name and Access Token field label remain visible; only the actual bearer-token value is hidden.
7. [07-microsoft-graph-me-200-ok.png](07-microsoft-graph-me-200-ok.png) — `GET https://graph.microsoft.com/v1.0/me` with **200 OK**, request configuration, auth endpoints, client ID, and the Graph JSON response structure. JSON keys, null fields, and non-personal values remain visible; phone number, personal name values, user principal name, directory object ID, and signed-in account labels are masked.
8. [08-postman-token-refresh-view.png](08-postman-token-refresh-view.png) — Postman Current Token view showing token name, access-token type, expiration/Refresh control, and Auto-refresh Token enabled. Only the actual token value is hidden.
9. [09-jwt-claim-inspection.png](09-jwt-claim-inspection.png) — Decoded JWT payload panel. The issuer/tenant, timestamps, authentication-context flags, application display name, application ID, and token-type claims remain visible. The encoded JWT is excluded; opaque authentication data, personal name values, and IP address are masked.
10. [10-oidc-discovery-document.png](10-oidc-discovery-document.png) — OpenID Connect discovery metadata. The issuer, authorization/token endpoints, JWKS URI, supported scopes/response types, and RS256 algorithm remain visible because these are public provider metadata, not credentials.
11. [11-jwks-key-id-match.png](11-jwks-key-id-match.png) — The matching Microsoft JWKS RSA key entry, including `kty`, `use`, `kid`, public modulus `n`, exponent `e`, certificate data `x5c`, and issuer metadata. JWKS contains public signing-key material and is not a secret.
12. [12-python-rs256-verification-success.png](12-python-rs256-verification-success.png) — Local Python verifier output showing the matching key ID and successful RS256 signature, issuer, audience, token-lifetime, and tenant checks. The token itself is not printed.

## Interpretation

The evidence demonstrates the completed lab from Entra app registration through OAuth 2.0 Authorization Code with PKCE, delegated Microsoft Graph access, the Postman token-refresh exercise, JWT claim inspection, OIDC discovery, JWKS key identification, and local RS256 signature/selected-claim validation.

Application/client IDs, tenant IDs, issuer and endpoint URLs, redirect URIs, scope strings, permission names, HTTP status codes, and public JWKS values are retained because they are non-secret technical configuration needed to understand and reproduce the setup. The Graph response keeps its JSON structure so the API result is useful as evidence while personal profile values are protected.

The documented lab ends after successful local RS256 signature and selected-claim verification. OIDC nonce validation was explored afterward but was **not completed** and is not represented as a finished result.

## What is intentionally redacted

Only values that should not be published are obscured: bearer/access-token values, any token-bearing strings, authorization-code material, signed-in personal account labels, phone number, personal name values, user principal name, user object ID, IP address, and opaque/session-specific authentication metadata. **Application/client IDs, tenant IDs, issuer and endpoint URLs, redirect URIs, scopes, permission names, public JWKS values, HTTP status codes, and non-secret settings are intentionally retained.**
