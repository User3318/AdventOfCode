import os
from typing import Callable


def get_text(dir: str, name: str, number: int, part: int = None) -> str:
	file = f"{dir}/{name}{number}_{str(part) if part else ''}.txt"
	if not os.path.exists(file):
		open(file, 'w+').close()
	return open(file, "r+").read()


def write_text(text: str, dir: str, name: str, number: int, part: int = None) -> None:
	file = f"{dir}/{name}{number}_{str(part) if part else ''}.txt"
	open(file, "w+").write(text)


def append_text(text: str, dir: str, name: str, number: int, part: int = None) -> None:
	file = f"{dir}/{name}{number}_{str(part) if part else ''}.txt"
	open(file, "a+").write(text)


def get_example_input(day: int, part: int = None):
	return get_text("data/input", "example", day, part)


def get_input(day: int, part: int = None):
	return get_text("data/input", "input", day, part)


def get_output(day: int, part: int = None):
	return get_text("data/output", "output", day, part)


def get_example_output(day: int, part: int = None):
	return get_text("data/output", "example", day, part)


def write_output(text: str, day: int, part: int = None):
	write_text(text, "data/output", "output", day, part)

def append_error(text: str, day: int, part: int = None):
	error_history = get_text("data/error", "error", day, part)
	new_error_history = ""
	for line in error_history.split("\n"):
		if line != text and line.strip() != "":
			new_error_history += line + "\n"
	new_error_history += text + "\n"
	write_text(new_error_history, "data/error", "error", day, part)

def is_text_in_error(text: str, day: int, part: int = None) -> bool:
	error_text = get_text("data/error", "error", day, part)
	return any(text.strip() == t.strip() for t in error_text.split("\n"))

def check_result(result: str, day: int, part: int = None):
	output_str = get_output(day, part)
	if output_str == result:
		print(f"Part {part}: {result} was already marked correct.")
		return True

	if is_text_in_error(result, day, part):
		print(f"Part {part}: {result} was already marked incorrect.")
		append_error(result, day, part)
		return False

	print(f"Part {part}: {result}")
	answer = input("Was answer correct? (y/n): ")
	while answer not in ["y", "n", "yes", "no"]:
		answer = input("[Invalid character]\nWas answer correct? (y/n): ")

	if answer in ["y", "yes"]:
		write_output(result, day, part)
		print(f"Part {part}: {result} is now marked correct.")
		return True
	else:
		append_error(result, day, part)
		print(f"Part {part}: {result} is now marked incorrect.")
		return False


def solve_parts(day: int, *part_solvers: Callable[[str], str]) -> None:
	finished = True
	for part_index, part_solver in enumerate(part_solvers):
		example_input_str, input_str = get_example_input(day, part_index + 1), get_input(day, part_index + 1)
		example_output_str = get_example_output(day, part_index + 1)

		example_result_str = part_solver(example_input_str)
		assert example_output_str == example_result_str, f"Part {part_index + 1}: expected {example_output_str}, got {example_result_str}"

		output_result_str = part_solver(input_str)

		finished &= check_result(output_result_str, day, part_index + 1)
	if finished:
		print(f"Day {day} solved")