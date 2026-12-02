import base64
import os
import shutil
import subprocess
import sys
from typing import Callable

from aoc import data

PartSolver = Callable[[str, bool], str]


def _ask_yes_no(question: str) -> bool:
	answer = input(question).strip().lower()
	while answer not in ("y", "n", "yes", "no"):
		answer = input(f"\t[Invalid input]\n{question}").strip().lower()
	return answer in ("y", "yes")


def _clipboard_commands() -> list[list[str]]:
	commands = []
	if os.environ.get("WAYLAND_DISPLAY"):
		commands.append(["wl-copy"])
	commands += [
		["xclip", "-selection", "clipboard"],
		["xsel", "--clipboard", "--input"],
		["pbcopy"],
		["clip.exe"],
	]
	return [cmd for cmd in commands if shutil.which(cmd[0])]


def copy_to_clipboard(result: str) -> None:
	"""Copy via a system clipboard tool if available, else via the OSC 52 terminal escape."""
	for cmd in _clipboard_commands():
		try:
			subprocess.run(cmd, input=result, text=True, check=True, timeout=5)
			print("\tCopied to clipboard.")
			return
		except (OSError, subprocess.SubprocessError):
			continue

	encoded = base64.b64encode(result.encode()).decode("ascii")
	sys.stdout.write(f"\033]52;c;{encoded}\a")
	sys.stdout.flush()
	print("\tSent to terminal clipboard (OSC 52).")



def check_result(year: int, day: int, part: int, result: str) -> bool:
	"""Compare against the accepted answer; if unknown, ask whether it was correct
	and remember the decision (output_N.txt / error_history_N.txt)."""
	expected = data.get_output(year, day, part)
	if expected:
		if result == expected:
			print(f"\tPart {part}: {result} correct.")
			return True
		print(f"\tPart {part}: {result} incorrect (expected {expected}).")
		return False

	if result in data.get_error_history(year, day, part):
		print(f"\tPart {part}: {result} incorrect (already submitted).")
		return False

	print(f"\tPart {part}: {result}")
	if not sys.stdin.isatty():
		return False
	if _ask_yes_no("\tUnchecked answer, copy to clipboard? (y/n): "):
		copy_to_clipboard(result)
	if _ask_yes_no("\tWas answer correct? (y/n): "):
		data.write_output(year, day, part, result)
		print(f"\tPart {part}: {result} is now marked correct.")
		return True
	data.append_to_error_history(year, day, part, result)
	print(f"\tPart {part}: {result} is now marked incorrect.")
	return False


def check_examples(year: int, day: int, part: int, solver: PartSolver) -> bool:
	"""Run the solver on every example of the part; False on the first mismatch,
	NotImplemented if the solver is not implemented."""
	examples = data.get_examples(year, day, part)
	if not examples:
		print(f"\tPart {part}: no example input, skipping example check.")
		return True
	for example in examples:
		label = f"example {example.number}" + (" (override)" if example.is_override else "")
		result = solver(example.input, True)
		if result is NotImplemented:
			return NotImplemented
		if example.expected and str(result) != example.expected:
			print(f"\tPart {part}: {label} failed, expected {example.expected}, got {result}")
			return False
		if not example.expected:
			print(f"\tPart {part}: {label} result {result} (no expected example output)")
	return True


def solve_parts(year: int, day: int, *part_solvers: PartSolver) -> bool:
	"""Run each part on the example first; only if it matches, run on the real input."""
	solved = True
	for part, solver in enumerate(part_solvers, start=1):
		examples_ok = check_examples(year, day, part, solver)
		if examples_ok is NotImplemented:
			print(f"\tPart {part}: not implemented.")
			solved = False
			continue
		if not examples_ok:
			solved = False
			continue

		input_str = data.get_input(year, day)
		if not input_str:
			print(f"\tPart {part}: no input.")
			solved = False
			continue
		result = solver(input_str, False)
		if result is NotImplemented:
			print(f"\tPart {part}: not implemented.")
			solved = False
			continue
		solved &= check_result(year, day, part, str(result))
	if solved:
		print(f"\tDay {day} solved!")
	return solved
