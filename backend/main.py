import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.concurrency import run_in_threadpool
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session

import config
from db.conn import create_db_and_tables, engine
from db.seed import seed_problems
from routers import auth, game, matches, user

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")


def _startup() -> None:
    if config.DEBUG_MODE:
        logging.getLogger("coderun").warning(
            "DEBUG_MODE activo: partidas de %ds y salto de retos habilitado.%s",
            config.DEBUG_MATCH_DURATION_SECONDS,
            " ¡Estás en APP_ENV=production: desactiva DEBUG_MODE!" if config.IS_PRODUCTION else "",
        )
    create_db_and_tables()
    if config.SEED_PROBLEMS:
        with Session(engine) as session:
            seed_problems(session)


@asynccontextmanager
async def lifespan(app: FastAPI):
    await run_in_threadpool(_startup)
    yield


app = FastAPI(
    title="CodeRun API",
    version="1.1.0",
    lifespan=lifespan,
    # La documentación interactiva solo en desarrollo
    docs_url=None if config.IS_PRODUCTION else "/docs",
    redoc_url=None,
    openapi_url=None if config.IS_PRODUCTION else "/openapi.json",
)

# La autenticación va en la cabecera Authorization (no en cookies): no hace falta allow_credentials.
app.add_middleware(
    CORSMiddleware,
    allow_origins=config.CORS_ORIGINS,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type"],
    allow_credentials=False,
)


@app.get("/health", include_in_schema=False)
def health():
    return {"status": "ok"}


app.include_router(game.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(matches.router)
