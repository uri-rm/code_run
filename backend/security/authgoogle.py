import logging

import httpx
from fastapi import HTTPException, status

import config

logger = logging.getLogger("coderun.auth")


async def verify_google_token(code: str, redirect_uri: str) -> dict:
    """Intercambia el authorization code por los datos del usuario de Google."""
    if not config.GOOGLE_CLIENT_ID or not config.GOOGLE_CLIENT_SECRET:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                            detail="Google login is not configured")
    if redirect_uri not in config.ALLOWED_REDIRECT_URIS:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="redirect_uri not allowed")

    try:
        async with httpx.AsyncClient(timeout=10.0) as client:
            token_response = await client.post(
                "https://oauth2.googleapis.com/token",
                data={
                    "code": code,
                    "client_id": config.GOOGLE_CLIENT_ID,
                    "client_secret": config.GOOGLE_CLIENT_SECRET,
                    "redirect_uri": redirect_uri,
                    "grant_type": "authorization_code",
                },
            )
            if token_response.status_code != 200:
                raise HTTPException(status_code=400, detail="Error exchanging code for token with Google")

            access_token = token_response.json().get("access_token")
            user_response = await client.get(
                "https://www.googleapis.com/oauth2/v2/userinfo",
                headers={"Authorization": f"Bearer {access_token}"},
            )
            if user_response.status_code != 200:
                raise HTTPException(status_code=400, detail="Error getting user info from Google")
            info = user_response.json()
    except httpx.HTTPError as exc:
        logger.warning("Google request failed: %s", exc)
        raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="Could not reach Google")

    if not info.get("email") or not info.get("verified_email", False):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Google account email is not verified")
    return info
