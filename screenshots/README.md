# Screenshot Evidence Guide

This guide explains the nine selected screenshots included in the companion archive `Entra-OAuth2-OIDC-PKCE-Lab-Screenshots.zip`.

The evidence set is intentionally limited to one screenshot per distinct completed milestone. Repeated attempts, failed troubleshooting screens, unfinished work, token/JWT payloads, and screenshots containing unnecessary personal or credential information were excluded.

## Evidence index

| # | File | What it demonstrates |
|---|---|---|
| 01 | `01-app-registration-overview.png` | Microsoft Entra app registration overview. Confirms the lab application was created. Identifier fields have been redacted. |
| 02 | `02-authentication-redirect-uris.png` | Authentication platform and Postman redirect URI configuration. Shows the registered callback configuration without exposing unrelated identifiers. |
| 03 | `03-api-permissions-user-read.png` | Microsoft Graph delegated `User.Read` permission selected for the signed-in-user profile test. |
| 04 | `04-postman-pkce-configuration.png` | Postman Authorization Code with PKCE configuration, including the S256 challenge method and scopes. Credential/endpoint details are masked where appropriate. |
| 05 | `05-microsoft-authentication-success.png` | Successful Microsoft Entra sign-in and return to the Postman callback confirmation page. Browser URL material that could contain an authorization code is excluded. |
| 06 | `06-microsoft-graph-me-200-ok.png` | Successful `GET https://graph.microsoft.com/v1.0/me` request with HTTP `200 OK`. Profile data and identifiers are masked/cropped. |
| 07 | `07-postman-token-refresh-view.png` | Postman's saved-token view showing the refresh control/automatic refresh capability and token expiry information. The bearer token value is masked. |
| 08 | `08-jwks-key-id-match.png` | Microsoft JWKS document with the signing-key `kid` matched to the ID token header. The JWKS public key material is public; no token is included. |
| 09 | `09-python-rs256-verification-success.png` | Local Python verifier output showing successful RS256 signature, JWKS key selection, issuer, audience, time-claim, and tenant checks. |

## How to restore the screenshots in this repository

1. Download the companion `Entra-OAuth2-OIDC-PKCE-Lab-Screenshots.zip` archive.
2. Extract it at the repository root.
3. Confirm that the nine PNG files appear inside `screenshots/` alongside this guide.

## Evidence boundary

The screenshots document work completed through successful local RS256 signature and selected-claim verification. The OIDC nonce configuration was attempted but not completed, so there is deliberately no nonce-validation screenshot or completion claim.

## Privacy and security

- Screenshots showing raw access tokens, ID tokens, refresh tokens, authorization codes, or complete JWT payloads were excluded.
- App, tenant, and user identifiers were redacted where they were not needed to demonstrate the result.
- Do not add live credentials, token values, personal profile data, or unredacted authentication URLs to this repository.
