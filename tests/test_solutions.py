"""Checks every solution against its example and the accepted answer.

Missing data is downloaded with the session token; without it (or without an
accepted answer) the test is skipped.
"""
import pytest

from aoc import data, solutions

CASES = [(year, day, part)
		 for year, day in solutions.discover()
		 for part in range(1, len(solutions.load_solvers(year, day)) + 1)]
IDS = [f"{year}-day{day:02d}-p{part}" for year, day, part in CASES]


def _skip(year: int, day: int, part: int, reason: str) -> None:
	pytest.skip(f"{year}-day{day:02d}-p{part}: {reason}")


def _solve(year: int, day: int, part: int, input_str: str, is_example: bool) -> str:
	result = solutions.load_solvers(year, day)[part - 1](input_str, is_example)
	if result is NotImplemented:
		_skip(year, day, part, "not implemented")
	return str(result)


@pytest.mark.parametrize("year,day,part", CASES, ids=IDS)
def test_example(year: int, day: int, part: int) -> None:
	example_input = data.get_example_input(year, day, part)
	expected = data.get_example_output(year, day, part)
	if not example_input or not expected:
		_skip(year, day, part, "no example data")
	assert _solve(year, day, part, example_input, True) == expected


@pytest.mark.parametrize("year,day,part", CASES, ids=IDS)
def test_answer(year: int, day: int, part: int) -> None:
	expected = data.get_output(year, day, part)
	if not expected:
		_skip(year, day, part, "no accepted answer yet")
	input_str = data.get_input(year, day)
	if not input_str:
		_skip(year, day, part, "no input")
	assert _solve(year, day, part, input_str, False) == expected
