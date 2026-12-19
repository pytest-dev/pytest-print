from __future__ import annotations

import itertools
from typing import TYPE_CHECKING

import pytest

from pytest_print import Formatter

if TYPE_CHECKING:
    from collections.abc import Callable


@pytest.fixture
def example(seed_test: Callable[[str], pytest.Pytester]) -> pytest.Pytester:
    return seed_test("example_print.py")


def test_progress_no_v(example: pytest.Pytester) -> None:
    result = example.runpytest()
    result.assert_outcomes(passed=2)
    assert "	start server from virtual env" not in result.outlines
    assert "global peace" not in result.outlines


def test_progress_v_no_relative(
    example: pytest.Pytester, monkeypatch: pytest.MonkeyPatch, extract_printer_text: Callable[[list[str]], str]
) -> None:
    monkeypatch.setattr("_pytest._io.terminalwriter.get_terminal_width", lambda: 80)
    monkeypatch.setenv("COLUMNS", str(80))
    result_verbose = example.runpytest("-v", "--print")
    result_verbose.assert_outcomes(passed=2)

    found = extract_printer_text(result_verbose.outlines)
    expected = """test_a.py::test_global_peace
	attempt global peace
	here we have global peace

test_a.py::test_global_peace PASSED
test_a.py::test_server_parallel_requests
	create virtual environment
	start server from virtual env
	do the parallel request test

test_a.py::test_server_parallel_requests PASSED
	teardown global peace
"""
    assert found == expected


def test_progress_v_relative(example: pytest.Pytester, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("pytest_print.default_timer", itertools.count(1).__next__)
    result_verbose_relative = example.runpytest(
        "--print",
        "-v",
        "--print-relative-time",
        "-k",
        "test_server_parallel_requests",
    )
    out = "\n".join(result_verbose_relative.outlines)
    result_verbose_relative.assert_outcomes(passed=1)

    assert "a.py::test_server_parallel_requests " in out, out
    output = (i.split("\t") for i in result_verbose_relative.outlines if i.startswith("\t"))
    found = [(float(relative), msg) for _, relative, msg in output]

    test = [m for _, m in sorted(i for i in found if "peace" not in i[1])]
    assert test == [
        "create virtual environment",
        "start server from virtual env",
        "do the parallel request test",
    ], test

    session = [m for _, m in sorted(i for i in found if "peace" in i[1])]
    assert session == [
        "attempt global peace",
        "teardown global peace",
    ], session


def test_progress_no_v_but_with_print_request(example: pytest.Pytester) -> None:
    result = example.runpytest("--print")
    result.assert_outcomes(passed=2)
    assert "	start server from virtual env" in result.outlines
    assert "	attempt global peace" in result.outlines


def test_relative_time_help_uses_seconds(pytester: pytest.Pytester) -> None:
    result = pytester.runpytest("--help")
    assert "--print-relative-time" in result.stdout.str()
    assert "Time in seconds" in result.stdout.str()
    assert "milliseconds" not in result.stdout.str()


@pytest.mark.parametrize(
    ("elapsed", "expected"),
    [
        pytest.param(None, "\tmessage", id="absent"),
        pytest.param(0, "\t[0.000]message", id="int-zero"),
        pytest.param(0.0, "\t[0.000]message", id="float-zero"),
        pytest.param(1.5, "\t[1.500]message", id="positive"),
    ],
)
def test_formatter_elapsed(elapsed: float | None, expected: str) -> None:
    assert Formatter(timer_fmt="[{elapsed:.3f}]")("message", 0, elapsed) == expected
