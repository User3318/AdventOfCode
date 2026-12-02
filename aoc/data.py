"""Paths and file access for puzzle data.

Layout per day: data/<year>/dayNN/
  input.txt                          puzzle input            (gitignored, downloaded)
  example_input_<part>_<n>.txt       example input           (gitignored, extracted)
  example_output_<part>_<n>.txt      expected example answer (gitignored, extracted)
  override/example_input_<part>_<n>.txt   hand-written example (committed)
  override/example_output_<part>_<n>.txt  hand-written answer  (committed)
  error_history_<part>.txt           answers marked wrong    (gitignored, private)
  output_<part>.txt                  accepted answer         (committed)

If a part has any override files, only the overrides are used for that part.
"""
import os
import re
from pathlib import Path
from typing import NamedTuple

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


class Example(NamedTuple):
	number: int
	input: str
	expected: str
	is_override: bool


OVERRIDE_DIR = "override"


def example_names(part: int, n: int) -> tuple[str, str]:
	return f"example_input_{part}_{n}.txt", f"example_output_{part}_{n}.txt"


def _example_numbers(directory: Path, part: int) -> list[int]:
	if not directory.is_dir():
		return []
	pattern = re.compile(rf"example_(?:input|output)_{part}_(\d+)\.txt")
	return sorted({int(m.group(1)) for f in directory.iterdir() if (m := pattern.fullmatch(f.name))})


def _migrate_legacy_examples(year: int, day: int, part: int) -> None:
	"""Rename example_*_<part>.txt (one example per part) to example_*_<part>_1.txt."""
	directory = day_dir(year, day)
	if _example_numbers(directory, part):
		return
	for kind in ("input", "output"):
		legacy = directory / f"example_{kind}_{part}.txt"
		if legacy.exists():
			legacy.rename(directory / f"example_{kind}_{part}_1.txt")


def has_override(year: int, day: int, part: int) -> bool:
	return bool(_example_numbers(day_dir(year, day) / OVERRIDE_DIR, part))


def _read_examples(directory: Path, part: int, is_override: bool) -> list[Example]:
	examples = []
	for n in _example_numbers(directory, part):
		input_name, output_name = example_names(part, n)
		input_file, output_file = directory / input_name, directory / output_name
		example_input = input_file.read_text() if input_file.exists() else ""
		expected = output_file.read_text().strip() if output_file.exists() else ""
		if example_input:
			examples.append(Example(n, example_input, expected, is_override))
	return examples


def get_examples(year: int, day: int, part: int) -> list[Example]:
	"""All examples of a part, sorted by number; overrides replace extracted examples."""
	directory = day_dir(year, day)
	if has_override(year, day, part):
		return _read_examples(directory / OVERRIDE_DIR, part, True)
	for p in (1, 2):  # before extracting, which writes both parts
		_migrate_legacy_examples(year, day, p)
	from aoc import fetch
	fetch.ensure_examples(year, day)
	return _read_examples(directory, part, False)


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
