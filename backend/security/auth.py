import time
import uuid
from datetime import datetime, timedelta, timezone
from typing import Optional

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt

import config

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/google")


class AuthError(Exception):
    """Token ausente, inválido, expirado o revocado."""


# jti -> instante (epoch) en que el token expira. En memoria: se pierde al reiniciar,
# pero como los tokens duran poco, la ventana de riesgo es pequeña.
_revoked: dict[str, float] = {}


def _purge_revoked() -> None:
    now = time.time()
    for jti in [j for j, exp in _revoked.items() if exp <= now]:
        _revoked.pop(jti, None)


def create_access_token(email: str, name: str, picture: Optional[str] = None,
                        expires_delta: Optional[timedelta] = None) -> str:
    expire = datetime.now(timezone.utc) + (expires_delta or timedelta(minutes=config.ACCESS_TOKEN_EXPIRE_MINUTES))
    claims = {"sub": email, "email": email, "name": name, "picture": picture,
              "jti": uuid.uuid4().hex, "exp": expire}
    return jwt.encode(claims, config.JWT_SECRET_KEY, algorithm=config.JWT_ALGORITHM)


def decode_token(token: str) -> dict:
    """Valida firma, expiración y revocación. Lanza AuthError si algo falla."""
    try:
        payload = jwt.decode(token, config.JWT_SECRET_KEY, algorithms=[config.JWT_ALGORITHM],
                             options={"require_exp": True})
    except JWTError as exc:
        raise AuthError("Invalid token") from exc
    if not payload.get("email") or not payload.get("jti"):
        raise AuthError("Invalid token")
    _purge_revoked()
    if payload["jti"] in _revoked:
        raise AuthError("Token has been revoked")
    return payload


def revoke_token(token: str) -> None:
    try:
        payload = jwt.decode(token, config.JWT_SECRET_KEY, algorithms=[config.JWT_ALGORITHM])
    except JWTError:
        return
    if payload.get("jti"):
        _revoked[payload["jti"]] = float(payload.get("exp", time.time()))


def get_current_user(token: str = Depends(oauth2_scheme)) -> dict:
    try:
        payload = decode_token(token)
    except AuthError as exc:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(exc),
                            headers={"WWW-Authenticate": "Bearer"})
    return {"email": payload["email"], "jti": payload["jti"]}
