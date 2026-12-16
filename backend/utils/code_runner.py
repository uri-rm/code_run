"""Ejecución segura del código del usuario.

Flujo: el código y los *inputs* (nunca los outputs esperados) entran a un contenedor
Docker efímero, sin red, con RAM/CPU/PIDs limitados y timeout. Dentro corre un pequeño
harness que llama a la función con cada input y devuelve los resultados como JSON tras un
marcador aleatorio. La comparación con lo esperado se hace aquí, fuera del contenedor.
"""
import json
import logging
import math
import secrets
import threading
from dataclasses import dataclass, field
from typing import Callable, Optional

import config
from utils.parse import build_args, parse_signature

logger = logging.getLogger("coderun.runner")

MAX_OUTPUT_CHARS = 2000

HARNESS = r'''
import os, sys, json, io, contextlib

_marker = os.environ.pop("CODERUN_MARKER")
_code = os.environ.pop("CODERUN_CODE")
_name = os.environ.pop("CODERUN_FUNC")
_cases = json.loads(os.environ.pop("CODERUN_ARGS"))
_real_stdout = sys.stdout


class _Capped(io.TextIOBase):
    def __init__(self, limit=2000):
        self.parts, self.size, self.limit = [], 0, limit
    def write(self, s):
        if self.size < self.limit:
            self.parts.append(s[: self.limit - self.size])
            self.size += len(self.parts[-1])
        return len(s)
    def getvalue(self):
        return "".join(self.parts)


def _emit(payload):
    _real_stdout.write("\n" + _marker + json.dumps(payload, default=repr) + "\n")
    _real_stdout.flush()


def _describe(exc):
    tb, line = exc.__traceback__, None
    while tb is not None:
        if tb.tb_frame.f_code.co_filename == "<solution>":
            line = tb.tb_lineno
        tb = tb.tb_next
    text = f"{type(exc).__name__}: {exc}"
    return text + (f" (line {line})" if line else "")


_buf = _Capped(2000)
_ns = {"__name__": "__solution__"}
try:
    with contextlib.redirect_stdout(_buf):
        exec(compile(_code, "<solution>", "exec"), _ns)
except BaseException as e:
    _emit({"status": "error", "error": _describe(e), "stdout": _buf.getvalue()})
    sys.exit(0)

_fn = _ns.get(_name)
if not callable(_fn):
    _emit({"status": "error", "error": f"Function '{_name}' is not defined", "stdout": _buf.getvalue()})
    sys.exit(0)

_results = []
for _args in _cases:
    try:
        with contextlib.redirect_stdout(_buf):
            _value = _fn(*_args)
        json.dumps(_value)
        _results.append({"ok": True, "value": _value})
    except BaseException as e:
        _results.append({"ok": False, "error": _describe(e)})
_emit({"status": "ok", "results": _results, "stdout": _buf.getvalue()})
'''


class SandboxError(Exception):
    """El sandbox no pudo ejecutar el código (no es culpa del usuario)."""


@dataclass
class ExecResult:
    stdout: str
    stderr: str
    exit_code: Optional[int]
    timed_out: bool = False


@dataclass
class RunResult:
    passed: bool
    status: str  # ok | wrong_answer | runtime_error | error | timeout | killed
    message: str  # texto en inglés (respaldo)
    stdout: str = ""
    params: dict = field(default_factory=dict)  # datos para que el cliente arme el mensaje en su idioma


Executor = Callable[[dict], ExecResult]
_slots = threading.BoundedSemaphore(config.MAX_CONCURRENT_RUNS)


def values_equal(got, expected) -> bool:
    """Comparación estricta de tipos básicos, con tolerancia para floats."""
    if isinstance(got, bool) or isinstance(expected, bool):
        return isinstance(got, bool) and isinstance(expected, bool) and got == expected
    if isinstance(got, int) and isinstance(expected, int):
        return got == expected
    if isinstance(got, (int, float)) and isinstance(expected, (int, float)):
        return math.isclose(got, expected, rel_tol=1e-9, abs_tol=1e-9)
    if isinstance(got, list) and isinstance(expected, list):
        return len(got) == len(expected) and all(values_equal(a, b) for a, b in zip(got, expected))
    if isinstance(got, dict) and isinstance(expected, dict):
        return got.keys() == expected.keys() and all(values_equal(got[k], expected[k]) for k in got)
    return type(got) is type(expected) and got == expected


def _short(value, limit=120) -> str:
    text = repr(value)
    return text if len(text) <= limit else text[: limit - 3] + "..."


def docker_executor(payload: dict) -> ExecResult:
    """Ejecuta el harness en un contenedor efímero y fuertemente restringido."""
    import docker
    from docker.errors import DockerException, ImageNotFound

    if not _slots.acquire(timeout=15):
        raise SandboxError("Server busy, try again in a moment")
    client = None
    container = None
    try:
        client = docker.from_env(timeout=30)
        container = client.containers.create(
            image=config.SANDBOX_IMAGE,
            command=["python", "-I", "-c", HARNESS],
            environment=payload,
            user="65534:65534",                      # nobody
            working_dir="/tmp",
            network_disabled=True,
            network_mode="none",
            read_only=True,
            tmpfs={"/tmp": "size=8m,noexec,nosuid,nodev"},
            mem_limit=config.SANDBOX_MEMORY,
            memswap_limit=config.SANDBOX_MEMORY,     # sin swap
            nano_cpus=int(config.SANDBOX_CPUS * 1e9),
            pids_limit=config.SANDBOX_PIDS_LIMIT,
            cap_drop=["ALL"],
            security_opt=["no-new-privileges"],
            labels={"app": "coderun-sandbox"},
        )
        container.start()
        timed_out, exit_code = False, None
        try:
            exit_code = container.wait(timeout=config.SANDBOX_TIMEOUT_SECONDS).get("StatusCode")
        except Exception:
            container.reload()
            if container.status != "running":
                raise
            timed_out = True
            container.kill()
        stdout = container.logs(stdout=True, stderr=False, tail=20).decode("utf-8", "replace")
        stderr = container.logs(stdout=False, stderr=True, tail=20).decode("utf-8", "replace")
        return ExecResult(stdout=stdout, stderr=stderr, exit_code=exit_code, timed_out=timed_out)
    except ImageNotFound as exc:
        raise SandboxError(f"Sandbox image '{config.SANDBOX_IMAGE}' not found. Run: docker pull {config.SANDBOX_IMAGE}") from exc
    except DockerException as exc:
        raise SandboxError(f"Docker error: {exc}") from exc
    finally:
        if container is not None:
            try:
                container.remove(force=True)
            except Exception:  # pragma: no cover
                logger.warning("Could not remove sandbox container", exc_info=True)
        if client is not None:
            client.close()
        _slots.release()


class CodeRunner:
    def __init__(self, code: str, function: str, test_cases: list, executor: Optional[Executor] = None):
        self.code = code
        self.function = function
        self.test_cases = test_cases
        self.executor = executor or docker_executor

    def run(self) -> RunResult:
        name, num_params = parse_signature(self.function)
        args_list = [build_args(num_params, t["input"]) for t in self.test_cases]
        marker = "@@CODERUN_" + secrets.token_hex(16) + "@@"

        raw = self.executor({
            "CODERUN_MARKER": marker,
            "CODERUN_CODE": self.code,
            "CODERUN_FUNC": name,
            "CODERUN_ARGS": json.dumps(args_list),
        })

        if raw.timed_out:
            return RunResult(False, "timeout", f"Time limit exceeded ({config.SANDBOX_TIMEOUT_SECONDS:g}s). Check for infinite loops.",
                             params={"seconds": config.SANDBOX_TIMEOUT_SECONDS})

        report = None
        for line in reversed(raw.stdout.splitlines()):
            if line.startswith(marker):
                try:
                    report = json.loads(line[len(marker):])
                except ValueError:
                    pass
                break
        if report is None:
            if raw.exit_code == 137:
                return RunResult(False, "killed", "Process killed (memory limit exceeded).")
            detail = (raw.stderr or "").strip()[-MAX_OUTPUT_CHARS:]
            return RunResult(False, "error", detail or "The program ended without returning a result.",
                             params={"error": detail})

        user_stdout = (report.get("stdout") or "")[:MAX_OUTPUT_CHARS]
        if report["status"] == "error":
            return RunResult(False, "error", report["error"], user_stdout, {"error": report["error"]})

        for i, (test, res, args) in enumerate(zip(self.test_cases, report["results"], args_list), start=1):
            call = f"{name}({', '.join(_short(a) for a in args)})"
            if not res["ok"]:
                return RunResult(False, "runtime_error", f"Runtime error on test {i}: {call} -> {res['error']}", user_stdout,
                                 {"test": i, "call": call, "error": res["error"]})
            if not values_equal(res["value"], test["output"]):
                return RunResult(False, "wrong_answer",
                                 f"Wrong answer on test {i}: {call} returned {_short(res['value'])}", user_stdout,
                                 {"test": i, "call": call, "got": _short(res["value"])})
        return RunResult(True, "ok", f"All {len(self.test_cases)} tests passed", user_stdout,
                         {"count": len(self.test_cases)})
