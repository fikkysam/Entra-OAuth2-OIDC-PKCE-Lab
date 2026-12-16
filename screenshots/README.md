# Screenshot evidence

## Evidence index

1. [01-app-registration-overview.png](01-app-registration-overview.png) — Microsoft Entra app registration overview showing the lab application was created. Application, object, and tenant identifiers are redacted.
2. [02-authentication-redirect-uris.png](02-authentication-redirect-uris.png) — Authentication platform configuration showing the Postman redirect URIs registered for the Mobile and desktop applications platform.
3. [03-api-permissions-user-read.png](03-api-permissions-user-read.png) — Microsoft Graph delegated `User.Read` permission configured for the signed-in-user profile request.
4. [04-postman-pkce-configuration.png](04-postman-pkce-configuration.png) — Postman OAuth 2.0 configuration showing Authorization Code (With PKCE), SHA-256 code challenge method, callback URL, and requested OIDC/Graph scopes. Sensitive configuration values are masked.
5. [05-microsoft-authentication-success.png](05-microsoft-authentication-success.png) — Microsoft Entra authentication completed and returned to Postman's callback confirmation page. The browser address bar is cropped to avoid exposing authorization-code material.
6. [06-postman-token-stored.png](06-postman-token-stored.png) — Postman's Manage Access Tokens view showing the saved token record. The bearer-token value is masked.
7. [07-microsoft-graph-me-200-ok.png](07-microsoft-graph-me-200-ok.png) — Successful `GET https://graph.microsoft.com/v1.0/me` request with HTTP `200 OK`, demonstrating that Microsoft Graph accepted the delegated access token.
8. [08-postman-token-refresh-view.png](08-postman-token-refresh-view.png) — Postman token view showing the token expiration/Refresh control and Auto-refresh Token setting. The access-token value is masked.
9. [09-jwt-claim-inspection.png](09-jwt-claim-inspection.png) — JWT claim inspection showing the decoded token structure and claim fields. Token text and personal or tenant-specific identifiers are excluded or redacted; this is claim inspection, not signature validation.
10. [10-oidc-discovery-document.png](10-oidc-discovery-document.png) — Microsoft OpenID Connect discovery document showing provider metadata such as issuer, authorization/token endpoints, supported scopes, and signing algorithm.
11. [11-jwks-key-id-match.png](11-jwks-key-id-match.png) — Microsoft JWKS entry showing the RSA signing-key `kid` corresponding to the ID token header. This demonstrates key identification, not signature verification by itself.
12. [12-python-rs256-verification-success.png](12-python-rs256-verification-success.png) — Local Python verification output confirming RS256 signature validation and successful issuer, audience, token-lifetime, key-ID, and tenant checks.

## Interpretation

The evidence documents the completed Microsoft Entra OAuth 2.0 Authorization Code flow with PKCE, delegated Microsoft Graph access, token refresh exercise, JWT claim inspection, OpenID Connect discovery, JWKS signing-key identification, and local RS256 signature validation.

The `200 OK` response for Microsoft Graph `/me` demonstrates that the acquired delegated access token was accepted by the API. The final Python output demonstrates that the ID token's signature and the selected claims passed the local validation checks implemented in the lab.

The documented lab ends at successful RS256 signature and selected-claim verification. OIDC nonce validation was explored afterward but was **not completed**, so it is not included as a completed step or screenshot.

## Privacy and security

Screenshots are selected to avoid publishing raw access tokens, ID tokens, refresh tokens, authorization codes, or complete encoded JWTs. Personal identity values and unnecessary tenant/application identifiers are redacted where they are not needed to understand the evidence. Do not add live credentials or token material to this repository.
