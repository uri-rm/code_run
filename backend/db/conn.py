from sqlalchemy import VARCHAR, create_engine, inspect, text
from sqlalchemy.engine import make_url
from sqlalchemy.pool import StaticPool
from sqlmodel import Session, SQLModel

import config

_url = make_url(config.DATABASE_URL)

if _url.get_backend_name() == "sqlite":
    # SQLite en memoria (tests): una única conexión compartida entre hilos.
    engine = create_engine(
        _url,
        echo=config.SQL_ECHO,
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
else:
    engine = create_engine(_url, echo=config.SQL_ECHO, pool_pre_ping=True, pool_recycle=1800)


def get_engine():
    return engine


def _migrate_problem_columns():
    """Bases creadas con la versión anterior tienen VARCHAR(255) en estas columnas; las pasa a TEXT."""
    if engine.dialect.name != "mysql":
        return
    inspector = inspect(engine)
    if not inspector.has_table("problem"):
        return
    columns = {c["name"]: c for c in inspector.get_columns("problem")}
    with engine.begin() as conn:
        for name in ("description", "examples", "test_cases"):
            if name in columns and isinstance(columns[name]["type"], VARCHAR):
                conn.execute(text(f"ALTER TABLE problem MODIFY COLUMN `{name}` TEXT NULL"))


def create_db_and_tables():
    # Importar los modelos registra las tablas en SQLModel.metadata
    from models import matches, problems, user  # noqa: F401

    SQLModel.metadata.create_all(engine)
    _migrate_problem_columns()


def get_session():
    with Session(engine) as session:
        yield session
