import asyncio
import json
import logging
import time
from datetime import datetime, timezone
from random import sample

from fastapi import APIRouter, Depends, Query, WebSocket, WebSocketDisconnect, status
from fastapi.concurrency import run_in_threadpool
from pydantic import ValidationError
from sqlmodel import Session, select

import config
from db.conn import engine, get_session
from models.matches import MatchData
from models.problems import Problem
from models.schemas import ProblemPublic, SubmitCodeData
from models.user import User
from security.auth import AuthError, decode_token, get_current_user
from utils.code_runner import CodeRunner, SandboxError

logger = logging.getLogger("coderun.game")
router = APIRouter(prefix="/game", tags=["game"])

WS_POLICY_VIOLATION = 1008
_active_users: set[int] = set()  # un usuario = una partida a la vez


def match_duration() -> int:
    """Duración de la partida en segundos: 30 en modo debug, 300 en normal."""
    return config.DEBUG_MATCH_DURATION_SECONDS if config.DEBUG_MODE else config.MATCH_DURATION_SECONDS


@router.get("/problems", response_model=list[ProblemPublic], status_code=status.HTTP_200_OK)
def read_problems(
    limit: int = Query(10, ge=1, le=20),
    exclude: str = Query("", max_length=1000, description="ids separados por coma que no se deben repetir"),
    session: Session = Depends(get_session),
    _user: dict = Depends(get_current_user),
):
    excluded = [int(x) for x in exclude.split(",") if x.strip().isdigit()][:200]
    stmt = select(Problem)
    if excluded:
        stmt = stmt.where(Problem.id.not_in(excluded))
    problems = session.exec(stmt).all()
    return sample(problems, k=min(limit, len(problems)))


# ───────────────────────── Partida (WebSocket) ─────────────────────────
# Protocolo (JSON):
#   cliente -> {"type": "auth", "token": "<jwt>"}                       (primer mensaje, obligatorio)
#   servidor-> {"type": "ready", "duration": 300, "debug": false}       (empieza el reloj del servidor)
#   cliente -> {"type": "submit_code", "data": {"problem_id": 3, "code": "..."}}
#   servidor-> {"type": "success"|"error", "code": "...", "params": {...}, "message": "...",
#               "output": "...", "stdout": "...", "solved": n}
#   cliente -> {"type": "skip"}                                         (SOLO en modo debug)
#   servidor-> {"type": "skipped", "solved": n}
#   servidor-> {"type": "time_up", "solved": n}                         (guarda la partida y cierra)
#
# `code` + `params` permiten al cliente mostrar el mensaje en el idioma del usuario;
# `message` es el texto en inglés de respaldo.


def _find_user_id(email: str) -> int | None:
    with Session(engine) as session:
        user = session.exec(select(User).where(User.email == email)).first()
        return user.id if user else None


def _load_problem(problem_id: int) -> tuple[str, list] | None:
    with Session(engine) as session:
        problem = session.get(Problem, problem_id)
        if problem is None or not problem.function or not problem.test_cases:
            return None
        return problem.function, json.loads(problem.test_cases)


def _save_match(user_id: int, solved: int) -> None:
    with Session(engine) as session:
        session.add(MatchData(user_id=user_id, amount_problems_solved=solved,
                              date=datetime.now(timezone.utc).replace(tzinfo=None)))
        session.commit()


async def _error(websocket: WebSocket, code: str, message: str, **params) -> None:
    await websocket.send_json({"type": "error", "code": code, "params": params, "message": message, "output": message})


async def _authenticate(websocket: WebSocket) -> int | None:
    """Espera el mensaje de auth. El token va en el mensaje, no en la URL (las URLs acaban en logs)."""
    try:
        msg = await asyncio.wait_for(websocket.receive_json(), timeout=config.WS_AUTH_TIMEOUT_SECONDS)
        if not isinstance(msg, dict) or msg.get("type") != "auth" or not isinstance(msg.get("token"), str):
            return None
        payload = decode_token(msg["token"])
    except (asyncio.TimeoutError, ValueError, AuthError):
        return None
    return await run_in_threadpool(_find_user_id, payload["email"])


async def _handle_submit(websocket: WebSocket, raw: dict, solved: set[int], deadline: float) -> None:
    try:
        data = SubmitCodeData.model_validate(raw.get("data"))
    except ValidationError:
        await _error(websocket, "empty_code", "Type some code")
        return
    if data.too_long():
        await _error(websocket, "code_too_long", f"Code too long (max {config.MAX_CODE_LENGTH} characters)",
                     max=config.MAX_CODE_LENGTH)
        return

    problem = await run_in_threadpool(_load_problem, data.problem_id)
    if problem is None:
        await _error(websocket, "unknown_problem", "Unknown problem")
        return
    function, test_cases = problem

    try:
        result = await run_in_threadpool(CodeRunner(data.code, function, test_cases).run)
    except SandboxError as exc:
        logger.error("Sandbox failure: %s", exc)
        await _error(websocket, "unavailable", "The code runner is unavailable right now")
        return

    in_time = time.monotonic() <= deadline + config.MATCH_GRACE_SECONDS
    if result.passed and in_time:
        solved.add(data.problem_id)
    output = result.message if not result.stdout else f"{result.message}\n--- your output ---\n{result.stdout}"
    await websocket.send_json({
        "type": "success" if result.passed else "error",
        "code": result.status,
        "params": result.params,
        "message": "Problem solved" if result.passed else "Code execution failed",
        "output": output,
        "stdout": result.stdout,
        "solved": len(solved),
    })


@router.websocket("/match")
async def match(websocket: WebSocket):
    await websocket.accept()

    try:
        user_id = await _authenticate(websocket)
    except WebSocketDisconnect:
        return
    if user_id is None or user_id in _active_users:
        await websocket.close(code=WS_POLICY_VIOLATION)
        return

    _active_users.add(user_id)
    try:
        duration = match_duration()
        deadline = time.monotonic() + duration
        await websocket.send_json({"type": "ready", "duration": duration, "debug": config.DEBUG_MODE})

        solved: set[int] = set()
        last_submit = 0.0
        while True:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                break
            try:
                raw = await asyncio.wait_for(websocket.receive_json(), timeout=remaining)
            except asyncio.TimeoutError:
                break
            except ValueError:
                await _error(websocket, "invalid_message", "Invalid message")
                continue

            if not isinstance(raw, dict):
                continue

            if raw.get("type") == "skip":
                # Saltar retos solo existe en modo debug; en producción el servidor lo rechaza.
                if config.DEBUG_MODE:
                    await websocket.send_json({"type": "skipped", "solved": len(solved)})
                else:
                    await _error(websocket, "debug_only", "Skipping is only available in debug mode")
                continue

            if raw.get("type") != "submit_code":
                continue
            now = time.monotonic()
            if now - last_submit < config.SUBMIT_COOLDOWN_SECONDS:
                await _error(websocket, "rate_limited", "Slow down: wait a second between submissions")
                continue
            last_submit = now
            await _handle_submit(websocket, raw, solved, deadline)

        await run_in_threadpool(_save_match, user_id, len(solved))
        await websocket.send_json({"type": "time_up", "solved": len(solved)})
        await websocket.close()
    except (WebSocketDisconnect, RuntimeError):
        pass  # el usuario salió antes de tiempo: la partida no se guarda
    finally:
        _active_users.discard(user_id)
