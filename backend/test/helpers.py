import os
import subprocess
import sys

import utils.code_runner as code_runner


def local_executor(payload: dict) -> code_runner.ExecResult:
    """Ejecuta el harness en un subproceso local (sin Docker). SOLO para tests."""
    env = {**os.environ, **payload}
    try:
        proc = subprocess.run([sys.executable, "-I", "-c", code_runner.HARNESS], env=env,
                              capture_output=True, text=True, timeout=5)
        return code_runner.ExecResult(proc.stdout, proc.stderr, proc.returncode)
    except subprocess.TimeoutExpired:
        return code_runner.ExecResult("", "", None, timed_out=True)
