from functools import reduce

from aoc import solve_parts

year, day = 2025, 6

add = "+"
multiply = "*"

def parse_input_part_1(input_str: str) -> tuple[list[list[int]], list[str]]:
	lines = input_str.splitlines()
	operation_list = [c for c in lines[-1].split(" ") if c.strip() != ""]

	number_list = [list() for _ in range(len(operation_list))]
	for line in lines[:-1]:
		for i, n in enumerate([int(n) for n in line.split(" ") if n.isdigit()]):
			number_list[i].append(n)
	return number_list, operation_list

def solve_part_1(input_str: str, is_example_input: bool) -> str:
	number_list, operation_list = parse_input_part_1(input_str)

	res = 0
	operation_lambda = lambda x, y: x * y if operation == multiply else x + y
	for numbers, operation in zip(number_list, operation_list):
		res += reduce(operation_lambda, numbers)
	return str(res)


def parse_input_part_2(input_str: str) -> tuple[list[list[int]], list[str]]:
	lines = input_str.splitlines()
	operation_list = [c for c in lines[-1].split(" ") if c.strip() != ""]

	max_col_len = max(map(len, lines[:-1]))
	number_lines = [l + (" " * (max_col_len - len(l))) for l in lines[:-1]]  #pad rows with spaces to same length
	number_list = [[]]
	for col in range(len(number_lines[0])):
		if all(r[col] == " " for r in number_lines):  #New number collection for new operation
			number_list.append([])
			continue

		#combine digits per row, multiply by 10 each time to get correct number
		number = 0
		for row in range(len(number_lines)):
			if number_lines[row][col].isdigit():
				number *= 10
				number += int(number_lines[row][col])
		number_list[-1].append(number)
	return number_list, operation_list


def solve_part_2(input_str: str, is_example_input: bool) -> str:
	number_list, operation_list = parse_input_part_2(input_str)

	res = 0
	operation_lambda = lambda x, y: x * y if operation == multiply else x + y
	for numbers, operation in zip(number_list, operation_list):
		res += reduce(operation_lambda, numbers)
	return str(res)


if __name__ == '__main__':
	solve_parts(year, day, solve_part_1, solve_part_2)
