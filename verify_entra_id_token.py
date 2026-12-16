"""Verify a Microsoft Entra ID token locally.

Prompts for an ID token without echoing it. Uses tenant OpenID Connect
metadata and JWKS to select the signing key, verify RS256, and validate
issuer, audience, time claims, and tenant ID.

This is a learning exercise, not a complete production OIDC client.
Nonce validation is not implemented in this completed lab snapshot.
"""

from __future__ import annotations

import json
from getpass import getpass
from urllib.request import urlopen

import jwt
from jwt import PyJWKClient

TENANT_ID = "YOUR_TENANT_ID"
CLIENT_ID = "YOUR_APPLICATION_CLIENT_ID"

DISCOVERY_URL = (
    f"https://login.microsoftonline.com/{TENANT_ID}"
    "/v2.0/.well-known/openid-configuration"
)
EXPECTED_ISSUER = f"https://login.microsoftonline.com/{TENANT_ID}/v2.0"


def main() -> None:
    if "YOUR_" in TENANT_ID or "YOUR_" in CLIENT_ID:
        raise ValueError(
            "Set TENANT_ID and CLIENT_ID in this local script before running it."
        )

    print("Microsoft Entra ID token verification")
    token = getpass("Paste a fresh ID token (input hidden): ").strip()

    if token.count(".") != 2:
        raise ValueError("Invalid JWT format; expected three dot-separated segments.")

    # Discovery metadata is retrieved from the configured tenant authority.
    with urlopen(DISCOVERY_URL, timeout=20) as response:
        metadata = json.load(response)

    issuer = metadata["issuer"]
    jwks_uri = metadata["jwks_uri"]

    if issuer != EXPECTED_ISSUER:
        raise ValueError("Discovery issuer does not match the configured tenant.")

    # Header is untrusted until signature verification; use it only to select kid.
    header = jwt.get_unverified_header(token)
    if header.get("alg") != "RS256":
        raise ValueError("Unexpected signing algorithm; expected RS256.")
    if not header.get("kid"):
        raise ValueError("JWT header does not contain kid.")

    print("Signing algorithm:", header["alg"])
    print("Retrieving the matching Microsoft JWKS key...")

    signing_key = PyJWKClient(jwks_uri).get_signing_key_from_jwt(token)

    claims = jwt.decode(
        token,
        signing_key.key,
        algorithms=["RS256"],
        audience=CLIENT_ID,
        issuer=issuer,
        options={"require": ["exp", "iat", "nbf", "iss", "aud"]},
    )

    if claims.get("tid") != TENANT_ID:
        raise ValueError("Token tenant ID does not match the configured tenant.")

    print("\nID TOKEN VALIDATION: SUCCESS")
    print("RS256 signature: VALID")
    print("JWKS key ID: MATCHED")
    print("Issuer: VALID")
    print("Audience: VALID")
    print("Token lifetime: VALID")
    print("Tenant ID: VALID")
    print("Token version:", claims.get("ver"))
    print("No token contents were printed.")


if __name__ == "__main__":
    try:
        main()
    except jwt.PyJWTError as exc:
        print("\nJWT VALIDATION FAILED:", exc)
        raise SystemExit(1)
    except Exception as exc:
        print("\nERROR:", exc)
        raise SystemExit(1)
