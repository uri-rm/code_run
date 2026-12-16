from datetime import timedelta

from sqlmodel import select

from models.user import User
from security.auth import create_access_token


def fake_google(email="new@example.com", name="New User", verified=True):
    async def _verify(code, redirect_uri):
        return {"email": email, "name": name, "picture": "http://pic", "verified_email": verified}
    return _verify


def test_google_login_creates_user_and_returns_token(client, session, monkeypatch):
    monkeypatch.setattr("routers.auth.verify_google_token", fake_google())
    res = client.post("/auth/google", json={"code": "abc", "redirect_uri": "postmessage"})
    assert res.status_code == 200
    body = res.json()
    assert body["token_type"] == "bearer" and body["user"]["email"] == "new@example.com"
    assert session.exec(select(User).where(User.email == "new@example.com")).one()

    # segundo login: no duplica
    client.post("/auth/google", json={"code": "abc", "redirect_uri": "postmessage"})
    assert len(session.exec(select(User)).all()) == 1

    # el token sirve
    me = client.get("/users/", headers={"Authorization": f"Bearer {body['access_token']}"})
    assert me.status_code == 200 and me.json()["email"] == "new@example.com"


def test_google_login_rejects_unknown_redirect_uri(client):
    res = client.post("/auth/google", json={"code": "abc", "redirect_uri": "http://evil.example"})
    assert res.status_code == 400


def test_google_login_validates_body(client):
    assert client.post("/auth/google", json={"code": "", "redirect_uri": "postmessage"}).status_code == 422


def test_protected_endpoints_require_token(client):
    assert client.get("/users/").status_code == 401
    assert client.get("/matches/").status_code == 401
    assert client.get("/game/problems").status_code == 401


def test_invalid_and_expired_tokens_are_rejected(client):
    assert client.get("/users/", headers={"Authorization": "Bearer garbage"}).status_code == 401
    expired = create_access_token("a@b.com", "A", expires_delta=timedelta(seconds=-5))
    assert client.get("/users/", headers={"Authorization": f"Bearer {expired}"}).status_code == 401


def test_logout_revokes_token(client, auth):
    _, headers = auth
    assert client.get("/users/", headers=headers).status_code == 200
    assert client.post("/auth/logout", headers=headers).status_code == 204
    assert client.get("/users/", headers=headers).status_code == 401


def test_user_not_in_db_gets_404(client, token_for):
    res = client.get("/users/", headers={"Authorization": f"Bearer {token_for('ghost@example.com')}"})
    assert res.status_code == 404
