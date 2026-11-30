"""Paths and file access for puzzle data.

Layout per day: data/<year>/dayNN/
  input.txt                 puzzle input            (gitignored, downloaded)
  example_input_<part>.txt  example input           (gitignored, extracted)
  example_output_<part>.txt expected example answer (gitignored, extracted)
  error_history_<part>.txt  answers marked wrong    (gitignored, private)
  output_<part>.txt         accepted answer         (committed)
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = Path(os.environ.get("AOC_DATA_DIR", ROOT / "data"))


def day_dir(year: int, day: int) -> Path:
	return DATA_DIR / str(year) / f"day{day:02d}"


def data_file(year: int, day: int, name: str) -> Path:
	return day_dir(year, day) / name


def read_text(year: int, day: int, name: str, create: bool = False) -> str:
	"""Read a data file. Missing files read as "" and, with create=True, are created
	empty so they can be filled by hand."""
	file = data_file(year, day, name)
	if not file.exists():
		if create:
			file.parent.mkdir(parents=True, exist_ok=True)
			file.touch()
		return ""
	return file.read_text()


def write_text(year: int, day: int, name: str, text: str) -> None:
	file = data_file(year, day, name)
	file.parent.mkdir(parents=True, exist_ok=True)
	file.write_text(text)


def get_input(year: int, day: int) -> str:
	from aoc import fetch
	fetch.ensure_input(year, day)
	return read_text(year, day, "input.txt", create=True)


def get_example_input(year: int, day: int, part: int) -> str:
	from aoc import fetch
	fetch.ensure_examples(year, day)
	return read_text(year, day, f"example_input_{part}.txt", create=True)


def get_example_output(year: int, day: int, part: int) -> str:
	from aoc import fetch
	fetch.ensure_examples(year, day)
	return read_text(year, day, f"example_output_{part}.txt", create=True).strip()


def get_output(year: int, day: int, part: int) -> str:
	return read_text(year, day, f"output_{part}.txt").strip()


def write_output(year: int, day: int, part: int, text: str) -> None:
	write_text(year, day, f"output_{part}.txt", text)


def get_error_history(year: int, day: int, part: int) -> list[str]:
	text = read_text(year, day, f"error_history_{part}.txt")
	return [line.strip() for line in text.splitlines() if line.strip()]


def append_to_error_history(year: int, day: int, part: int, answer: str) -> None:
	history = [a for a in get_error_history(year, day, part) if a != answer.strip()]
	history.append(answer.strip())
	write_text(year, day, f"error_history_{part}.txt", "\n".join(history) + "\n")
