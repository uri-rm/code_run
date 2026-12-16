import pytest

from utils.parse import build_args, parse_signature, parse_test_cases


def test_parse_signature():
    assert parse_signature("sumNums(a, b)") == ("sumNums", 2)
    assert parse_signature("isPrime(n)") == ("isPrime", 1)
    assert parse_signature("noArgs()") == ("noArgs", 0)
    assert parse_signature("  f( x )  ") == ("f", 1)


@pytest.mark.parametrize("bad", ["", "sumNums", "1abc(a)", "__import__('os').system('x')", "f(a"])
def test_parse_signature_rejects_garbage(bad):
    with pytest.raises(ValueError):
        parse_signature(bad)


def test_build_args_single_param_takes_whole_input():
    assert build_args(1, 5) == [5]
    assert build_args(1, [1, 2]) == [[1, 2]]
    assert build_args(1, [5]) == [[5]]          # antes se expandía por error a f(5)
    assert build_args(1, "hola") == ["hola"]
    assert build_args(1, [[1, 2], [3]]) == [[[1, 2], [3]]]


def test_build_args_multi_param_expands_list():
    assert build_args(2, [1, 2]) == [1, 2]
    assert build_args(2, [[1, 2, 3], 2]) == [[1, 2, 3], 2]
    assert build_args(0, None) == []


def test_build_args_wrong_arity():
    with pytest.raises(ValueError):
        build_args(2, [1])
    with pytest.raises(ValueError):
        build_args(2, 5)


def test_parse_test_cases():
    assert parse_test_cases("Input: 2 Output: 4") == {"input": 2, "output": 4}
    assert parse_test_cases("Input: [1,2] Output: [2,1]") == {"input": [1, 2], "output": [2, 1]}
