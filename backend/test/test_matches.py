from datetime import datetime

from models.matches import MatchData


def test_read_matches_only_own_and_newest_first(client, auth, make_user, session):
    user, headers = auth
    other = make_user("other@example.com", "Other")
    session.add_all([
        MatchData(user_id=user.id, date=datetime(2026, 1, 1, 10), amount_problems_solved=2),
        MatchData(user_id=user.id, date=datetime(2026, 2, 1, 10), amount_problems_solved=5),
        MatchData(user_id=other.id, date=datetime(2026, 3, 1, 10), amount_problems_solved=9),
    ])
    session.commit()

    res = client.get("/matches/", headers=headers)
    assert res.status_code == 200
    data = res.json()
    assert [m["amount_problems_solved"] for m in data] == [5, 2]
    assert data[0]["date"].endswith("Z")


def test_read_matches_empty(client, auth):
    _, headers = auth
    assert client.get("/matches/", headers=headers).json() == []


def test_clients_cannot_create_matches(client, auth):
    """El puntaje lo calcula el servidor; ya no existe POST /matches/."""
    _, headers = auth
    res = client.post("/matches/", headers=headers,
                      json={"date": "2026-01-01T00:00:00", "amount_problems_solved": 999})
    assert res.status_code == 405
