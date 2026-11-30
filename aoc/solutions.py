import importlib
import sys
from typing import Callable
from pathlib import Path

from aoc.data import ROOT

TEMPLATE = '''from aoc import solve_parts

year, day = {year}, {day}


def solve_part_1(input_str: str, is_example_input: bool) -> str:
	return NotImplemented


def solve_part_2(input_str: str, is_example_input: bool) -> str:
	return NotImplemented


if __name__ == '__main__':
	solve_parts(year, day, solve_part_1, solve_part_2)
'''


def solution_file(year: int, day: int) -> Path:
	return ROOT / f"y{year}" / f"day{day:02d}.py"


def create_solution(year: int, day: int) -> Path:
	file = solution_file(year, day)
	file.parent.mkdir(exist_ok=True)
	(file.parent / "__init__.py").touch()
	file.write_text(TEMPLATE.format(year=year, day=day))
	return file


def discover(year: int | None = None) -> list[tuple[int, int]]:
	"""All (year, day) pairs with a solution file, sorted."""
	found = []
	for file in ROOT.glob("y[0-9][0-9][0-9][0-9]/day[0-9][0-9].py"):
		y, d = int(file.parent.name[1:]), int(file.stem[3:])
		if year is None or y == year:
			found.append((y, d))
	return sorted(found)


def load_solvers(year: int, day: int) -> list[Callable[[str, bool], str]]:
	if str(ROOT) not in sys.path:
		sys.path.insert(0, str(ROOT))
	module = importlib.import_module(f"y{year}.day{day:02d}")
	return [getattr(module, f"solve_part_{part}") for part in (1, 2) if hasattr(module, f"solve_part_{part}")]
