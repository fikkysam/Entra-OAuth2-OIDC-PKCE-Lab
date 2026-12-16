# Architecture overview

## Actors

- **User:** Authenticates with Microsoft Entra ID.
- **Postman:** Public OAuth client used to exercise Authorization Code with PKCE.
- **Microsoft Entra ID:** Authorization server and OpenID Provider.
- **Microsoft Graph:** Resource server receiving the delegated access token.
- **Local Python verifier:** Retrieves discovery metadata/JWKS and verifies the ID token signature and selected claims.

## Authorization Code with PKCE

1. Postman creates a high-entropy `code_verifier`.
2. Postman derives an S256 `code_challenge`.
3. Postman sends an authorization request including the challenge and requested scopes.
4. Microsoft Entra authenticates the user and obtains consent as required.
5. Microsoft Entra redirects an authorization code to the registered Postman callback.
6. Postman sends the code and original verifier to the token endpoint.
7. Microsoft Entra validates the PKCE proof and returns tokens.
8. Postman presents the access token to Microsoft Graph.

## Token audiences

- **ID token:** Intended for the client application; used by the client to learn about the authenticated user.
- **Access token:** Intended for the resource API; used to authorize API calls.

The two token types must not be substituted for one another.

## Verification flow

The Python exercise reads the ID token header's key ID (`kid`), locates the corresponding public RSA key in the tenant's JWKS, verifies the RS256 signature, and checks issuer, audience, time claims, and tenant ID.

This lab snapshot ends at successful RS256 signature and selected-claim verification. OIDC nonce validation was not completed.
