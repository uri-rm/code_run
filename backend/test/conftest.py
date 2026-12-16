import os

# Debe ir ANTES de importar la app: la configuración se lee al importar.
os.environ["JWT_SECRET_KEY"] = "test-secret-key-" + "x" * 40
os.environ["DATABASE_URL"] = "sqlite://"
os.environ["SEED_PROBLEMS"] = "false"
os.environ["GOOGLE_CLIENT_ID"] = "test-client-id"
os.environ["GOOGLE_CLIENT_SECRET"] = "test-client-secret"

import json  # noqa: E402

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402
from sqlmodel import Session, SQLModel  # noqa: E402

import config  # noqa: E402
import utils.code_runner as code_runner  # noqa: E402
from db.conn import create_db_and_tables, engine  # noqa: E402
from main import app  # noqa: E402
from models.problems import Problem  # noqa: E402
from models.user import User  # noqa: E402
from security.auth import create_access_token  # noqa: E402
from .helpers import local_executor  # noqa: E402


@pytest.fixture(autouse=True)
def db():
    create_db_and_tables()
    yield
    SQLModel.metadata.drop_all(engine)


@pytest.fixture(autouse=True)
def sandbox(monkeypatch):
    monkeypatch.setattr(code_runner, "docker_executor", local_executor)
    monkeypatch.setattr(config, "SUBMIT_COOLDOWN_SECONDS", 0.0)
    monkeypatch.setattr(config, "SANDBOX_TIMEOUT_SECONDS", 5.0)


@pytest.fixture
def session():
    with Session(engine) as s:
        yield s


@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c


@pytest.fixture
def make_user(session):
    def _make(email="player@example.com", username="Player"):
        user = User(username=username, email=email)
        session.add(user)
        session.commit()
        session.refresh(user)
        return user
    return _make


@pytest.fixture
def token_for():
    return lambda email="player@example.com": create_access_token(email=email, name="Player")


@pytest.fixture
def auth(make_user, token_for):
    """Crea un usuario y devuelve (user, headers)."""
    user = make_user()
    return user, {"Authorization": f"Bearer {token_for(user.email)}"}


@pytest.fixture
def sum_problem(session):
    problem = Problem(
        title="Add two numbers", description="Return the sum.", examples="Input: 2, 3 Output: 5",
        function="sumNums(a, b)",
        test_cases=json.dumps([{"input": [1, 2], "output": 3}, {"input": [-1, 5], "output": 4}]),
    )
    session.add(problem)
    session.commit()
    session.refresh(problem)
    return problem
