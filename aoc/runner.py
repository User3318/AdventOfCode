import base64
import os
import shutil
import subprocess
import sys
import time
from typing import Callable

from aoc import data

PartSolver = Callable[[str, bool], str]


def _ask_yes_no(question: str) -> bool:
	"""Ctrl-D counts as no."""
	try:
		answer = input(question).strip().lower()
		while answer not in ("y", "n", "yes", "no"):
			answer = input(f"\t[Invalid input]\n{question}").strip().lower()
	except EOFError:
		print("n")
		return False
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



def check_result(year: int, day: int, part: int, result: str, label: str) -> bool:
	"""Compare against the accepted answer; if unknown, ask whether it was correct
	and remember the decision (output_N.txt / error_history_N.txt)."""
	expected = data.get_output(year, day, part)
	if expected:
		if result == expected:
			print(f"\t{label}: {result} correct.")
			return True
		print(f"\t{label}: {result} incorrect (expected {expected}).")
		return False

	if result in data.get_error_history(year, day, part):
		print(f"\t{label}: {result} incorrect (already submitted).")
		return False

	print(f"\t{label}: {result} (unchecked)")
	if not sys.stdin.isatty():
		return False
	if _ask_yes_no("\tCopy to clipboard? (y/n): "):
		copy_to_clipboard(result)
	if _ask_yes_no("\tWas the answer correct? (y/n): "):
		data.write_output(year, day, part, result)
		print(f"\t{result} is now marked correct.")
		return True
	data.append_to_error_history(year, day, part, result)
	print(f"\t{result} is now marked incorrect.")
	return False


def _read_multiline(prompt: str) -> str:
	"""Read pasted lines (blank lines allowed) until Ctrl-D."""
	print(prompt)
	lines = []
	while True:
		try:
			lines.append(input())
		except EOFError:
			break
	text = "\n".join(lines).strip("\n")
	return text + "\n" if text.strip() else ""


def _ask_answer(label: str) -> str:
	answer = input(f"\tExpected answer for {label}: ").strip()
	while not answer:
		answer = input(f"\tExpected answer for {label} (must not be empty): ").strip()
	return answer


def _can_ask(year: int, day: int, part: int) -> bool:
	"""Interactive, and the part's text is visible (part 2 only once part 1 is solved)."""
	return sys.stdin.isatty() and (part == 1 or bool(data.get_output(year, day, 1)))


def complete_examples(year: int, day: int, part: int) -> None:
	"""Ask for the missing answers of examples that only have an input."""
	if not _can_ask(year, day, part):
		return
	for example in data.get_examples(year, day, part):
		if example.expected:
			continue
		preview = example.input.splitlines()
		print(f"\tExample {example.number} has no expected answer. Its input:")
		for line in preview[:5]:
			print(f"\t\t{line}")
		if len(preview) > 5:
			print(f"\t\t... ({len(preview) - 5} more lines)")
		answer = input(f"\tExpected answer for example {example.number} (empty = remove this example): ").strip()
		if answer:
			data.set_example_answer(year, day, part, example.number, answer)
		else:
			data.remove_example(year, day, part, example.number)
			print(f"\tExample {example.number} removed.")


def ask_examples(year: int, day: int, part: int) -> list[data.Example]:
	"""Ask for the examples of a part interactively. Part 2 only once part 1 is solved,
	its text is not visible before."""
	if not _can_ask(year, day, part) or data.has_no_example(year, day, part):
		return []
	print("\tNo example yet.")
	if part == 2:
		part_1 = data.get_examples(year, day, 1)
		if part_1 and _ask_yes_no(f"\tReuse the {len(part_1)} example input(s) of part 1? (y/n): "):
			for example in part_1:
				answer = _ask_answer(f"part 1 example {example.number}")
				data.add_example(year, day, part, example.input, answer)
			if not _ask_yes_no("\tAdd another example? (y/n): "):
				return data.get_examples(year, day, part)
	while True:
		example_input = _read_multiline(
			f"\tPaste example input, finish with Ctrl-D on an empty line (empty = skip):")
		if not example_input:
			if not data.get_examples(year, day, part) and _ask_yes_no(
					"\tThis part has no example, don't ask again? (y/n): "):
				data.mark_no_example(year, day, part)
			break
		n = data.add_example(year, day, part, example_input, _ask_answer("this example"))
		print(f"\tSaved as example {n}.")
		if not _ask_yes_no("\tAdd another example? (y/n): "):
			break
	return data.get_examples(year, day, part)


def _format_ms(seconds: float) -> str:
	ms = seconds * 1000
	if ms < 1:
		return f"{ms:.2f} ms"
	return f"{ms:.1f} ms" if ms < 100 else f"{ms:,.0f} ms"


def _timed(solver: PartSolver, input_str: str, is_example: bool) -> tuple[object, str]:
	start = time.perf_counter()
	result = solver(input_str, is_example)
	return result, _format_ms(time.perf_counter() - start)


def check_examples(year: int, day: int, part: int, solver: PartSolver) -> bool:
	"""Run the solver on every example of the part; False on the first mismatch,
	NotImplemented if the solver is not implemented. Asks for examples if there are none."""
	complete_examples(year, day, part)
	examples = data.get_examples(year, day, part) or ask_examples(year, day, part)
	if not examples:
		reason = "This part has no example" if data.has_no_example(year, day, part) else "No example"
		print(f"\t{reason}, skipping example check.")
		return True
	for example in examples:
		result, duration = _timed(solver, example.input, True)
		if result is NotImplemented:
			return NotImplemented
		label = f"Example {example.number} ({duration})"
		if not example.expected:
			print(f"\t{label}: {result} (no expected answer)")
		elif str(result) == example.expected:
			print(f"\t{label}: {result} correct.")
		else:
			print(f"\t{label}: {result} incorrect (expected {example.expected}).")
			return False
	return True


def solve_parts(year: int, day: int, *part_solvers: PartSolver) -> bool:
	"""Run each part on the examples first; only if they match, run on the real input."""
	solved = True
	for part, solver in enumerate(part_solvers, start=1):
		print(f"PART {part}:")
		examples_ok = check_examples(year, day, part, solver)
		if examples_ok is NotImplemented:
			print("\tNot implemented.")
			solved = False
			continue
		if not examples_ok:
			print("\tSkipping puzzle input.")
			solved = False
			continue

		input_str = data.get_input(year, day)
		if not input_str:
			print("\tNo puzzle input.")
			solved = False
			continue
		result, duration = _timed(solver, input_str, False)
		if result is NotImplemented:
			print("\tNot implemented.")
			solved = False
			continue
		solved &= check_result(year, day, part, str(result), f"Puzzle ({duration})")
	if solved:
		print(f"Day {day} solved!")
	return solved
