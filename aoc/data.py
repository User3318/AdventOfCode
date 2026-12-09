"""Paths and file access for puzzle data.

Layout per day: data/<year>/dayNN/  (gitignored plain-text working copy)
  input.txt                          puzzle input (downloaded)
  example_input_<part>_<n>.txt       example input (entered by hand)
  example_output_<part>_<n>.txt      expected example answer
  no_example_<part>.txt              marker: the part has no example, don't ask
  error_history_<part>.txt           answers marked wrong
  output_<part>.txt                  accepted answer

Every day is also stored encrypted in vault/<year>/dayNN.bin, which is committed
(see aoc/vault.py): missing local files are restored from it on first access,
and every write updates it.
"""
import os
import re
from pathlib import Path
from typing import NamedTuple

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = Path(os.environ.get("AOC_DATA_DIR", ROOT / "data"))

_unpacked: set[tuple[int, int]] = set()


def day_dir(year: int, day: int) -> Path:
	return DATA_DIR / str(year) / f"day{day:02d}"


def ensure_unpacked(year: int, day: int) -> None:
	"""Restore missing local files of a day from the vault (once per run)."""
	if (year, day) not in _unpacked:
		from aoc import vault
		vault.unpack_day(year, day)
		_unpacked.add((year, day))


def data_file(year: int, day: int, name: str) -> Path:
	ensure_unpacked(year, day)
	return day_dir(year, day) / name


def read_text(year: int, day: int, name: str) -> str:
	"""Read a data file; missing files read as ""."""
	file = data_file(year, day, name)
	return file.read_text() if file.exists() else ""


def write_text(year: int, day: int, name: str, text: str) -> None:
	from aoc import vault
	file = data_file(year, day, name)
	file.parent.mkdir(parents=True, exist_ok=True)
	file.write_text(text)
	vault.pack_day(year, day)


def get_input(year: int, day: int) -> str:
	from aoc import fetch
	fetch.ensure_input(year, day)
	return read_text(year, day, "input.txt")


class Example(NamedTuple):
	number: int
	input: str
	expected: str


def example_names(part: int, n: int) -> tuple[str, str]:
	return f"example_input_{part}_{n}.txt", f"example_output_{part}_{n}.txt"


def _example_numbers(year: int, day: int, part: int) -> list[int]:
	ensure_unpacked(year, day)
	directory = day_dir(year, day)
	if not directory.is_dir():
		return []
	pattern = re.compile(rf"example_(?:input|output)_{part}_(\d+)\.txt")
	return sorted({int(m.group(1)) for f in directory.iterdir() if (m := pattern.fullmatch(f.name))})


def get_examples(year: int, day: int, part: int) -> list[Example]:
	"""All examples of a part with non-empty input, sorted by number."""
	examples = []
	for n in _example_numbers(year, day, part):
		input_name, output_name = example_names(part, n)
		example_input = read_text(year, day, input_name)
		if example_input:
			examples.append(Example(n, example_input, read_text(year, day, output_name).strip()))
	return examples


def add_example(year: int, day: int, part: int, example_input: str, expected: str) -> int:
	"""Store an example under the next free number and return that number."""
	n = max(_example_numbers(year, day, part), default=0) + 1
	input_name, output_name = example_names(part, n)
	write_text(year, day, output_name, expected.strip() + "\n")
	write_text(year, day, input_name, example_input)
	return n


def set_example_answer(year: int, day: int, part: int, n: int, expected: str) -> None:
	write_text(year, day, example_names(part, n)[1], expected.strip() + "\n")


def remove_example(year: int, day: int, part: int, n: int) -> None:
	"""Empty the example's files (deleted files would be restored from the vault)."""
	for name in example_names(part, n):
		if data_file(year, day, name).exists():
			write_text(year, day, name, "")


def has_no_example(year: int, day: int, part: int) -> bool:
	return bool(read_text(year, day, f"no_example_{part}.txt"))


def mark_no_example(year: int, day: int, part: int) -> None:
	write_text(year, day, f"no_example_{part}.txt", "This part has no example.\n")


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
