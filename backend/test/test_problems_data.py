import json
import re
from pathlib import Path

from sqlmodel import select

from db.seed import PROBLEMS_FILE, seed_problems
from models.problems import Problem
from utils.parse import build_args, parse_signature

PROBLEMS = json.loads(Path(PROBLEMS_FILE).read_text(encoding="utf-8"))


def test_there_are_many_problems():
    assert len(PROBLEMS) >= 150


def test_titles_and_function_names_are_unique():
    titles = [p["title"] for p in PROBLEMS]
    names = [parse_signature(p["function"])[0] for p in PROBLEMS]
    assert len(set(titles)) == len(titles)
    assert len(set(names)) == len(names)


def test_every_problem_is_well_formed():
    for p in PROBLEMS:
        name, nparams = parse_signature(p["function"])
        assert re.fullmatch(r"[a-zA-Z_]\w*", name)
        assert p["description"].strip(), p["title"]
        assert "Input:" in p["examples"] and "Output:" in p["examples"], p["title"]
        assert len(p["test_cases"]) >= 2, p["title"]
        for t in p["test_cases"]:
            assert set(t) == {"input", "output"}, p["title"]
            build_args(nparams, t["input"])  # no debe lanzar


def test_seed_is_idempotent(session):
    first = seed_problems(session)
    assert first == len(PROBLEMS)
    assert seed_problems(session) == 0
    assert len(session.exec(select(Problem)).all()) == len(PROBLEMS)
