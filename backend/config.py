"""Configuración de la aplicación. Todo sale de variables de entorno (o de backend/.env).

Nunca escribas secretos en este archivo: copia .env.example a .env y complétalo.
"""
import os
from pathlib import Path

from urllib.parse import quote_plus

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env")


def _str(name: str, default: str = "") -> str:
    return os.getenv(name, default).strip()


def _int(name: str, default: int) -> int:
    return int(_str(name, str(default)))


def _float(name: str, default: float) -> float:
    return float(_str(name, str(default)))


def _bool(name: str, default: bool) -> bool:
    return _str(name, str(default)).lower() in ("1", "true", "yes", "on")


def _list(name: str, default: str) -> list[str]:
    return [v.strip() for v in _str(name, default).split(",") if v.strip()]


# ── Entorno ──────────────────────────────────────────────────────────────
APP_ENV = _str("APP_ENV", "development")
IS_PRODUCTION = APP_ENV == "production"

# ── Base de datos ────────────────────────────────────────────────────────
if _str("DATABASE_URL"):
    DATABASE_URL = _str("DATABASE_URL")
else:
    DATABASE_URL = "mysql+pymysql://{user}:{password}@{host}:{port}/{name}".format(
        user=quote_plus(_str("DB_USER", "root")),
        password=quote_plus(_str("DB_PASSWORD")),
        host=_str("DB_HOST", "127.0.0.1"),
        port=_int("DB_PORT", 3306),
        name=_str("DB_NAME", "coderun"),
    )
SQL_ECHO = _bool("SQL_ECHO", False)
SEED_PROBLEMS = _bool("SEED_PROBLEMS", True)

# ── JWT ──────────────────────────────────────────────────────────────────
JWT_SECRET_KEY = _str("JWT_SECRET_KEY")
if len(JWT_SECRET_KEY) < 32:
    raise RuntimeError(
        "JWT_SECRET_KEY no está definida o es demasiado corta (mínimo 32 caracteres). "
        "Genera una con:  python -c \"import secrets; print(secrets.token_urlsafe(48))\""
    )
JWT_ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = _int("ACCESS_TOKEN_EXPIRE_MINUTES", 60 * 24)

# ── Google OAuth ─────────────────────────────────────────────────────────
GOOGLE_CLIENT_ID = _str("GOOGLE_CLIENT_ID")
GOOGLE_CLIENT_SECRET = _str("GOOGLE_CLIENT_SECRET")
# redirect_uri que el frontend puede usar ("postmessage" es el valor del flujo popup de Google)
ALLOWED_REDIRECT_URIS = _list(
    "ALLOWED_REDIRECT_URIS", "postmessage,http://localhost:3000,http://localhost:5173"
)

# ── CORS ─────────────────────────────────────────────────────────────────
CORS_ORIGINS = _list("CORS_ORIGINS", "http://localhost:3000,http://localhost:5173")

# ── Modo debug ───────────────────────────────────────────────────────────
# En modo debug las partidas duran DEBUG_MATCH_DURATION_SECONDS (30 s) y el cliente puede saltar retos.
DEBUG_MODE = _bool("DEBUG_MODE", False)
DEBUG_MATCH_DURATION_SECONDS = _int("DEBUG_MATCH_DURATION_SECONDS", 30)

# ── Partidas ─────────────────────────────────────────────────────────────
MATCH_DURATION_SECONDS = _int("MATCH_DURATION_SECONDS", 300)
MATCH_GRACE_SECONDS = _float("MATCH_GRACE_SECONDS", 2.0)  # tolerancia por latencia
SUBMIT_COOLDOWN_SECONDS = _float("SUBMIT_COOLDOWN_SECONDS", 1.0)
WS_AUTH_TIMEOUT_SECONDS = _float("WS_AUTH_TIMEOUT_SECONDS", 5.0)
MAX_CODE_LENGTH = _int("MAX_CODE_LENGTH", 5000)

# ── Sandbox de ejecución de código (Docker) ──────────────────────────────
SANDBOX_IMAGE = _str("SANDBOX_IMAGE", "python:3.11-slim")
SANDBOX_TIMEOUT_SECONDS = _float("SANDBOX_TIMEOUT_SECONDS", 10.0)
SANDBOX_MEMORY = _str("SANDBOX_MEMORY", "128m")
SANDBOX_CPUS = _float("SANDBOX_CPUS", 0.5)
SANDBOX_PIDS_LIMIT = _int("SANDBOX_PIDS_LIMIT", 64)
MAX_CONCURRENT_RUNS = _int("MAX_CONCURRENT_RUNS", 4)
