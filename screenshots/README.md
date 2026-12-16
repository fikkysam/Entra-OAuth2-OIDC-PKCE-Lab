# Screenshots — Microsoft Entra OAuth 2.0 + OIDC PKCE Lab

This evidence set contains **12 selected screenshots** in workflow order. Each image supports a separate completed milestone. Repeated captures, failed troubleshooting screens, and unfinished work have been excluded.

> **Privacy and security:** These are sanitized copies of the working screenshots. Raw access tokens, ID tokens, refresh tokens, authorization codes, and encoded JWT text are not included. Personal identity values and the token-bearing portions of screenshots are masked. Some screenshots retain tenant-specific discovery metadata URLs; a tenant ID is an identifier, not an authentication credential. Never publish live credentials or token material.

## Screenshot 01 — Microsoft Entra app registration overview

![App registration overview](01-app-registration-overview.png)

Shows the lab application registration in Microsoft Entra ID. Application, object, and tenant identifiers and the signed-in account label are redacted.

## Screenshot 02 — Authentication redirect URI configuration

![Authentication redirect URIs](02-authentication-redirect-uris.png)

Shows the Authentication page and the Postman callback redirect URIs registered for the Mobile and desktop applications platform.

## Screenshot 03 — Microsoft Graph delegated permission

![Microsoft Graph User.Read permission](03-api-permissions-user-read.png)

Shows the Microsoft Graph delegated `User.Read` permission selected for the signed-in-user profile request.

## Screenshot 04 — Postman Authorization Code with PKCE configuration

![Postman PKCE configuration](04-postman-pkce-configuration.png)

Shows Postman configured for Authorization Code (With PKCE), SHA-256 code challenge method, callback URL, and the delegated OIDC/Graph scopes. Tenant-specific endpoint and application values are masked.

## Screenshot 05 — Microsoft authentication succeeded

![Microsoft sign-in success](05-microsoft-authentication-success.png)

Shows the Postman callback confirmation page reporting that the authentication call succeeded. The browser address bar is cropped out to avoid exposing the authorization code in the callback URL.

## Screenshot 06 — Postman access token stored

![Postman token record](06-postman-token-stored.png)

Shows Postman's Manage Access Tokens detail panel and the named token record. The complete bearer-token value is masked.

## Screenshot 07 — Microsoft Graph `/me` returned 200 OK

![Microsoft Graph /me 200 OK](07-microsoft-graph-me-200-ok.png)

Shows the `GET https://graph.microsoft.com/v1.0/me` request with HTTP `200 OK`. Personal profile response data is outside the crop; tenant-specific auth values are masked.

## Screenshot 08 — Postman token refresh view

![Postman token refresh](08-postman-token-refresh-view.png)

Shows the selected token, its displayed expiration/Refresh control, and Auto-refresh Token enabled. The access-token value is masked.

## Screenshot 09 — JWT claim inspection

![JWT claim inspection](09-jwt-claim-inspection.png)

Shows the decoded JWT payload claim structure. The encoded token column, tenant/application identifiers, opaque authentication metadata, and personal identity values are excluded or redacted. The screenshot illustrates claim inspection, not signature validation.

## Screenshot 10 — OpenID Connect discovery document

![OIDC discovery document](10-oidc-discovery-document.png)

Shows the tenant-specific OpenID Connect discovery JSON and provider metadata, including issuer, endpoint locations, supported response types/scopes, and the RS256 signing algorithm. The tenant ID is an identifier in the public discovery metadata, not a credential; no token values are present.

## Screenshot 11 — Microsoft JWKS signing-key identifier match

![JWKS key ID match](11-jwks-key-id-match.png)

Shows the ID token header's `kid` matched to the corresponding RSA public-key entry in Microsoft's JWKS document. This identifies the candidate key; the cryptographic signature verification is evidenced separately in screenshot 12.

## Screenshot 12 — Local Python RS256 verification succeeded

![Python RS256 verification success](12-python-rs256-verification-success.png)

Shows the local Python verifier reporting a valid RS256 signature and successful matching-key, issuer, audience, token-lifetime, and tenant checks. No token value is printed.

---

## Evidence boundary

The documented lab ends after successful local RS256 signature verification and selected ID-token claim validation. OIDC nonce validation was attempted as a follow-on but was **not completed** and is not represented as a finished result.
