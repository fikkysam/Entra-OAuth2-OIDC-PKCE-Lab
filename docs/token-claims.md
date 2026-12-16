# JWT claim analysis

## Access token (Microsoft Graph)

Claims examined during the lab:

| Claim | Meaning |
|---|---|
| `aud` | Intended API audience; Microsoft Graph in this exercise |
| `iss` | Issuing Microsoft Entra authority |
| `tid` | Tenant identifier |
| `oid` | User object identifier within the tenant |
| `appid` | Client application identifier in the access token |
| `scp` | Delegated scopes granted to the client |
| `iat` | Issued-at time |
| `nbf` | Not-before time |
| `exp` | Expiration time |
| `amr` | Authentication methods referenced by the token |

## ID token (client application)

Claims examined during the lab:

| Claim | Meaning |
|---|---|
| `aud` | Client application the ID token is issued to |
| `iss` | Issuer |
| `sub` | Subject identifier |
| `oid` | User object identifier |
| `tid` | Tenant identifier |
| `name` | Display name claim, when present |
| `preferred_username` | Preferred sign-in identifier, when present |
| `iat`, `nbf`, `exp` | Token timing claims |
| `ver` | Token version |

## Interpretation

The access token is presented to the resource API. The ID token communicates authentication information to the client application. They are not interchangeable.

Decoding a JWT only displays its claims. Applications must validate the signature and relevant claims before trusting the token.

No live token values, tenant-specific identifiers, usernames, or personal data are included in this document.
