"""Command line interface.

  aoc                 run today's puzzle (creates it if missing)
  aoc 2026 3          run day 3 of 2026 (creates it if missing)
  aoc 2025            run all days of 2025
"""
import argparse
import datetime
import sys

from aoc import data, solutions, vault
from aoc.runner import solve_parts


def puzzle_today() -> tuple[int, int] | None:
	# Puzzles unlock at midnight US Eastern time (UTC-5).
	now = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=5)
	return (now.year, now.day) if now.month == 12 else None


def run_day(year: int, day: int) -> bool:
	if not solutions.solution_file(year, day).exists():
		file = solutions.create_solution(year, day)
		print(f"Created {file.relative_to(data.ROOT)}")
	print(f"{year} Day {day}:")
	vault.pack_day(year, day)  # picks up files edited by hand in data/
	return solve_parts(year, day, *solutions.load_solvers(year, day))


def run_year(year: int) -> bool:
	days = solutions.discover(year)
	if not days:
		print(f"No solutions for {year}.")
		return False
	unsolved = [day for _, day in days if not run_day(year, day)]
	if unsolved:
		print(f"Not solved: {', '.join(map(str, unsolved))}")
		return False
	print(f"All days of {year} solved!")
	return True


def main() -> int:
	parser = argparse.ArgumentParser(prog="aoc", description="Run Advent of Code solutions.")
	parser.add_argument("year", nargs="?", type=int, help="year; without day: run all days of the year")
	parser.add_argument("day", nargs="?", type=int, help="day (1-25)")
	args = parser.parse_args()

	if args.year is None:
		today = puzzle_today()
		if today is None:
			parser.error("It is not December, please specify year and day.")
		ok = run_day(*today)
	elif args.day is None:
		ok = run_year(args.year)
	else:
		if not 1 <= args.day <= 25:
			parser.error("day must be between 1 and 25")
		ok = run_day(args.year, args.day)
	return 0 if ok else 1


if __name__ == "__main__":
	sys.exit(main())
