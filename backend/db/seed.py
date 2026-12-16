"""Sincroniza db/problems.json con la tabla `problem` (idempotente).

* Los retos cuyo título no existe se insertan.
* Los que ya existen se actualizan solo si su contenido cambió (así las correcciones llegan
  también a bases de datos creadas con versiones anteriores).
Nunca se borra nada: partidas y usuarios no se tocan.
"""
import json
import logging
from pathlib import Path

from sqlmodel import Session, select

from models.problems import Problem

logger = logging.getLogger("coderun.seed")
PROBLEMS_FILE = Path(__file__).with_name("problems.json")


def seed_problems(session: Session) -> int:
    """Devuelve cuántos retos se insertaron o actualizaron."""
    data = json.loads(PROBLEMS_FILE.read_text(encoding="utf-8"))
    existing = {p.title: p for p in session.exec(select(Problem)).all()}
    changed = 0
    for item in data:
        fields = {
            "description": item["description"],
            "examples": item["examples"],
            "test_cases": json.dumps(item["test_cases"], ensure_ascii=False),
            "function": item["function"],
        }
        problem = existing.get(item["title"])
        if problem is None:
            session.add(Problem(title=item["title"], **fields))
            changed += 1
        elif any(getattr(problem, key) != value for key, value in fields.items()):
            for key, value in fields.items():
                setattr(problem, key, value)
            session.add(problem)
            changed += 1
    session.commit()
    if changed:
        logger.info("Seed: %d retos insertados/actualizados", changed)
    return changed
