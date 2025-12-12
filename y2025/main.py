import datetime
import os
import subprocess
import sys
from typing import Callable


def get_day_directory(day: int) -> str:
	return f"data/day{day:02d}"


def get_text(file_name: str, day: int, part: int) -> str:
	file = f"{get_day_directory(day)}/{file_name}_{part}.txt"
	if not os.path.exists(get_day_directory(day)):
		os.makedirs(get_day_directory(day))
	if not os.path.exists(file):
		open(file, 'w+').close()
	return open(file, "r+").read()


def write_text(text: str, file_name: str, day: int, part: int) -> None:
	file = f"{get_day_directory(day)}/{file_name}_{part}.txt"
	open(file, "w+").write(text)


def append_text(text: str, file_name: str, day: int, part: int) -> None:
	file = f"{get_day_directory(day)}/{file_name}_{part}.txt"
	open(file, "a+").write(text)


def get_example_input(day: int, part: int) -> str:
	return get_text("example_input", day, part)


def get_input(day: int, part: int) -> str:
	return get_text("input", day, part)


def get_output(day: int, part: int) -> str:
	return get_text("output", day, part)


def get_example_output(day: int, part: int) -> str:
	return get_text("example_output", day, part)


def write_output(text: str, day: int, part: int):
	write_text(text, "output", day, part)


def append_to_error_history(text: str, day: int, part):
	error_history = get_text("error_history", day, part)
	new_error_history = ""
	for line in error_history.split("\n"):
		if line != text and line.strip() != "":
			new_error_history += line + "\n"
	new_error_history += text + "\n"
	write_text(new_error_history, "error_history", day, part)


def is_text_in_error(text: str, day: int, part) -> bool:
	error_text = get_text("error_history", day, part)
	return any(text.strip() == t.strip() for t in error_text.split("\n"))


def check_result(result: str, day: int, part):
	output_str = get_output(day, part)

	if is_text_in_error(result, day, part):
		print(f"\tPart {part}: {result} incorrect.")
		append_to_error_history(result, day, part)
		return False

	if output_str == result:
		print(f"\tPart {part}: {result} correct.")
		return True

	print(f"\tPart {part}: {result}")
	answer = input("\tWas answer correct? (y/n): ")
	while answer not in ["y", "n", "yes", "no"]:
		answer = input("\t[Invalid character]\n\tWas answer correct? (y/n): ")

	if answer in ["y", "yes"]:
		write_output(result, day, part)
		print(f"\tPart {part}: {result} is now marked correct.")
		return True
	else:
		append_to_error_history(result, day, part)
		print(f"\tPart {part}: {result} is now marked incorrect.")
		return False


def solve_parts(day: int, *part_solvers: Callable[[str, bool], str]) -> None:
	finished = True
	for part_index, part_solver in enumerate(part_solvers):
		example_input_str, input_str = get_example_input(day, part_index + 1), get_input(day, part_index + 1)
		example_output_str = get_example_output(day, part_index + 1)

		example_result_str = part_solver(example_input_str, True)
		assert example_output_str == example_result_str, f"Part {part_index + 1}: expected {example_output_str}, got {example_result_str}"

		output_result_str = part_solver(input_str, False)

		finished &= check_result(output_result_str, day, part_index + 1)
	if finished:
		print(f"\tDay {day} solved!")


def init_empty_solution_template(solver_file: str, day: int) -> None:
	print(f"Day {day} initialized")
	template_text = open("data/day_template.py", "r").read()
	open(solver_file, "w+").write(template_text.replace("day = 0", f"day = {day}"))


def run_solution_for_day(solver_file: str, day: int) -> int:
	print(f"Day {day}:")
	return subprocess.call(['python3', solver_file])

def run_all_days() -> None:
	solutions = [f for f in os.listdir() if f.startswith("day") and f.endswith(".py")]
	all_solved = True
	for solution in sorted(solutions):
		all_solved ^= run_solution_for_day(solution, int(solution[3:5]))

	if all_solved:
		print("All days solved!")


if __name__ == '__main__':
	run_all_days()
	exit(0)
	day = int(sys.argv[1]) if len(sys.argv) > 1 else (datetime.datetime.today() - datetime.timedelta(hours=8)).day
	file_to_run = f"day{day:02d}.py"

	if not os.path.isfile(file_to_run):
		init_empty_solution_template(file_to_run, day)
	run_solution_for_day(file_to_run, day)