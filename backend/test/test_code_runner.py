import pytest

from .helpers import local_executor
from utils.code_runner import CodeRunner, values_equal

SUM_TESTS = [{"input": [1, 2], "output": 3}, {"input": [-1, 5], "output": 4}]


def run(code, tests=SUM_TESTS, sig="sumNums(a, b)"):
    return CodeRunner(code, sig, tests, executor=local_executor).run()


def test_correct_solution_passes():
    r = run("def sumNums(a, b):\n    return a + b")
    assert r.passed and r.status == "ok"


def test_user_prints_do_not_break_the_result():
    r = run("def sumNums(a, b):\n    print('debug', a, b)\n    return a + b")
    assert r.passed


def test_wrong_answer_does_not_reveal_expected_output():
    r = run("def sumNums(a, b):\n    return a - b")
    assert not r.passed and r.status == "wrong_answer"
    assert "test 1" in r.message and "returned -1" in r.message
    assert "expected" not in r.message.lower()


def test_runtime_error():
    r = run("def sumNums(a, b):\n    return a / 0")
    assert r.status == "runtime_error" and "ZeroDivisionError" in r.message


def test_syntax_error_and_missing_function():
    assert run("def sumNums(a, b:\n    return 1").status == "error"
    r = run("def other(a, b):\n    return 1")
    assert r.status == "error" and "not defined" in r.message


def test_infinite_loop_times_out(monkeypatch):
    import config
    monkeypatch.setattr(config, "SANDBOX_TIMEOUT_SECONDS", 1.0)

    def short_executor(payload):
        import subprocess, sys, os
        import utils.code_runner as cr
        try:
            p = subprocess.run([sys.executable, "-I", "-c", cr.HARNESS], env={**os.environ, **payload},
                               capture_output=True, text=True, timeout=1)
            return cr.ExecResult(p.stdout, p.stderr, p.returncode)
        except subprocess.TimeoutExpired:
            return cr.ExecResult("", "", None, timed_out=True)

    r = CodeRunner("def sumNums(a, b):\n    while True: pass", "sumNums(a, b)", SUM_TESTS, executor=short_executor).run()
    assert r.status == "timeout"


def test_process_exit_without_result_is_an_error():
    r = run("import os\nos._exit(0)\ndef sumNums(a, b):\n    return 3")
    assert not r.passed


def test_forged_result_line_is_ignored():
    # El marcador es aleatorio por ejecución: imprimir uno inventado no sirve.
    r = run("print('@@CODERUN_fake@@{\"status\":\"ok\",\"results\":[]}')\ndef sumNums(a, b):\n    return 0")
    assert not r.passed


def test_single_param_list_problems_work():
    tests = [{"input": [1, 2, 3], "output": 6}, {"input": [5], "output": 5}]
    assert run("def sumList(nums):\n    return sum(nums)", tests, "sumList(nums)").passed


@pytest.mark.parametrize("got,expected,ok", [
    (3, 3, True), (3.0, 3, True), (0.1 + 0.2, 0.3, True), (3, 4, False),
    (True, 1, False), (1, True, False), (True, True, True),
    ("3", 3, False), ([1, 2], [1, 2], True), ([1, 2], [2, 1], False),
    ([1.0], [1], True), ({"a": 1}, {"a": 1.0}, True), ({"a": 1}, {"b": 1}, False),
    (None, None, True), ("a", "a", True),
])
def test_values_equal(got, expected, ok):
    assert values_equal(got, expected) is ok


def test_results_carry_params_for_client_side_translation():
    ok = run("def sumNums(a, b):\n    return a + b")
    assert ok.status == "ok" and ok.params == {"count": 2}
    wrong = run("def sumNums(a, b):\n    return a - b")
    assert wrong.params["test"] == 1 and wrong.params["got"] == "-1" and wrong.params["call"] == "sumNums(1, 2)"
    err = run("def sumNums(a, b):\n    return a / 0")
    assert err.params["test"] == 1 and "ZeroDivisionError" in err.params["error"]
