import json

import pytest
from sqlmodel import select
from starlette.websockets import WebSocketDisconnect

import config
from models.matches import MatchData
from models.problems import Problem

GOOD = "def sumNums(a, b):\n    return a + b"
BAD = "def sumNums(a, b):\n    return a - b"


def connect(client, token):
    ws = client.websocket_connect("/game/match")
    conn = ws.__enter__()
    conn.send_json({"type": "auth", "token": token})
    return ws, conn


def submit(conn, problem_id, code):
    conn.send_json({"type": "submit_code", "data": {"problem_id": problem_id, "code": code}})
    return conn.receive_json()


# ── REST ──
def test_problems_hide_test_cases(client, auth, sum_problem):
    _, headers = auth
    res = client.get("/game/problems", headers=headers)
    assert res.status_code == 200
    items = res.json()
    assert items[0]["function"] == "sumNums(a, b)"
    assert "test_cases" not in items[0]


def test_problems_limit_and_exclude(client, auth, session):
    _, headers = auth
    for i in range(6):
        session.add(Problem(title=f"P{i}", description="d", examples="Input: 1 Output: 1",
                            function=f"f{i}(a)", test_cases="[]"))
    session.commit()
    assert len(client.get("/game/problems?limit=3", headers=headers).json()) == 3
    all_ids = [p["id"] for p in client.get("/game/problems?limit=20", headers=headers).json()]
    rest = client.get(f"/game/problems?limit=20&exclude={','.join(map(str, all_ids[:4]))}", headers=headers).json()
    assert sorted(p["id"] for p in rest) == sorted(all_ids[4:])
    assert client.get("/game/problems?limit=999", headers=headers).status_code == 422


# ── WebSocket ──
def test_ws_requires_valid_auth_message(client):
    with client.websocket_connect("/game/match") as ws:
        ws.send_json({"type": "auth", "token": "nope"})
        with pytest.raises(WebSocketDisconnect):
            ws.receive_json()
    with client.websocket_connect("/game/match") as ws:
        ws.send_json({"type": "submit_code", "data": {}})  # sin auth
        with pytest.raises(WebSocketDisconnect):
            ws.receive_json()


def test_ws_token_in_query_string_is_not_accepted(client, auth, token_for):
    with client.websocket_connect(f"/game/match?token={token_for()}") as ws:
        ws.send_json({"type": "submit_code", "data": {}})
        with pytest.raises(WebSocketDisconnect):
            ws.receive_json()


def test_ws_solve_and_fail(client, auth, token_for, sum_problem):
    ws, conn = connect(client, token_for())
    try:
        assert conn.receive_json() == {"type": "ready", "duration": config.MATCH_DURATION_SECONDS, "debug": False}

        res = submit(conn, sum_problem.id, BAD)
        assert res["type"] == "error" and "Wrong answer" in res["output"] and res["solved"] == 0
        # código + params para que el cliente traduzca el mensaje
        assert res["code"] == "wrong_answer" and res["params"]["test"] == 1 and "sumNums(" in res["params"]["call"]

        res = submit(conn, sum_problem.id, GOOD)
        assert res["type"] == "success" and res["solved"] == 1
        assert res["code"] == "ok" and res["params"] == {"count": 2}

        # resolver el mismo reto otra vez no suma
        assert submit(conn, sum_problem.id, GOOD)["solved"] == 1
    finally:
        ws.__exit__(None, None, None)


def test_ws_ignores_client_supplied_test_cases(client, auth, token_for, sum_problem):
    """Antes el cliente mandaba sus propios test_cases: ahora se ignoran."""
    ws, conn = connect(client, token_for())
    try:
        conn.receive_json()
        conn.send_json({"type": "submit_code", "data": {
            "problem_id": sum_problem.id, "code": BAD, "function": "x()",
            "test_cases": json.dumps([{"input": [1, 1], "output": 0}])}})
        assert conn.receive_json()["type"] == "error"
    finally:
        ws.__exit__(None, None, None)


def test_ws_validation_errors(client, auth, token_for, sum_problem, monkeypatch):
    monkeypatch.setattr(config, "MAX_CODE_LENGTH", 50)
    ws, conn = connect(client, token_for())
    try:
        conn.receive_json()
        res = submit(conn, sum_problem.id, "")
        assert res["message"] == "Type some code" and res["code"] == "empty_code"
        res = submit(conn, sum_problem.id, "x" * 51)
        assert "too long" in res["message"] and res["code"] == "code_too_long" and res["params"] == {"max": 50}
        assert submit(conn, 99999, GOOD)["code"] == "unknown_problem"
        conn.send_text("esto no es json")
        assert conn.receive_json()["code"] == "invalid_message"
    finally:
        ws.__exit__(None, None, None)


def test_ws_submission_cooldown(client, auth, token_for, sum_problem, monkeypatch):
    monkeypatch.setattr(config, "SUBMIT_COOLDOWN_SECONDS", 60.0)
    ws, conn = connect(client, token_for())
    try:
        conn.receive_json()
        assert submit(conn, sum_problem.id, BAD)["type"] == "error"
        res = submit(conn, sum_problem.id, GOOD)
        assert "Slow down" in res["message"] and res["code"] == "rate_limited"
    finally:
        ws.__exit__(None, None, None)


def test_ws_only_one_match_per_user(client, auth, token_for):
    ws1, c1 = connect(client, token_for())
    try:
        assert c1.receive_json()["type"] == "ready"
        with client.websocket_connect("/game/match") as ws2:
            ws2.send_json({"type": "auth", "token": token_for()})
            with pytest.raises(WebSocketDisconnect):
                ws2.receive_json()
    finally:
        ws1.__exit__(None, None, None)


def test_ws_time_up_saves_server_side_score(client, auth, token_for, sum_problem, session, monkeypatch):
    user, _ = auth
    monkeypatch.setattr(config, "MATCH_DURATION_SECONDS", 2)
    ws, conn = connect(client, token_for())
    try:
        assert conn.receive_json()["type"] == "ready"
        assert submit(conn, sum_problem.id, GOOD)["type"] == "success"
        assert conn.receive_json() == {"type": "time_up", "solved": 1}
    finally:
        ws.__exit__(None, None, None)
    session.expire_all()
    matches = session.exec(select(MatchData).where(MatchData.user_id == user.id)).all()
    assert [m.amount_problems_solved for m in matches] == [1]


def test_ws_leaving_early_saves_nothing(client, auth, token_for, session):
    ws, conn = connect(client, token_for())
    conn.receive_json()
    ws.__exit__(None, None, None)
    assert session.exec(select(MatchData)).all() == []


# ── Modo debug ──
def test_ws_normal_mode_rejects_skip(client, auth, token_for):
    ws, conn = connect(client, token_for())
    try:
        assert conn.receive_json()["debug"] is False
        conn.send_json({"type": "skip"})
        res = conn.receive_json()
        assert res["type"] == "error" and res["code"] == "debug_only"
    finally:
        ws.__exit__(None, None, None)


def test_ws_debug_mode_short_match_and_skip(client, auth, token_for, sum_problem, session, monkeypatch):
    user, _ = auth
    monkeypatch.setattr(config, "DEBUG_MODE", True)
    monkeypatch.setattr(config, "DEBUG_MATCH_DURATION_SECONDS", 2)
    ws, conn = connect(client, token_for())
    try:
        # la duración sale del modo debug (no de MATCH_DURATION_SECONDS) y el cliente se entera
        assert conn.receive_json() == {"type": "ready", "duration": 2, "debug": True}
        conn.send_json({"type": "skip"})
        assert conn.receive_json() == {"type": "skipped", "solved": 0}
        assert submit(conn, sum_problem.id, GOOD)["solved"] == 1
        conn.send_json({"type": "skip"})
        assert conn.receive_json() == {"type": "skipped", "solved": 1}   # saltar no suma ni resta
        assert conn.receive_json() == {"type": "time_up", "solved": 1}
    finally:
        ws.__exit__(None, None, None)
    session.expire_all()
    assert [m.amount_problems_solved for m in session.exec(select(MatchData).where(MatchData.user_id == user.id)).all()] == [1]
