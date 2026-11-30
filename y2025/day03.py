from aoc import solve_parts

year, day = 2025, 3

def get_max_joltage_part_1(line: str) -> int:
	first, second = '0', '0'
	for i, c in enumerate(line):
		if c > first and i < len(line) - 1:
			first = c
			second = '0'
		elif c > second:
			second = c
	return int(first) * 10 + int(second)

def solve_part_1(input_str: str, is_example_input: bool) -> str:
	max_sum = 0
	for line in input_str.splitlines():
		max_sum += get_max_joltage_part_1(line)
	return str(max_sum)

def get_max_joltage_part_2(line: str) -> int:
	batteries = ['0'] * 12
	for i, c in enumerate(line):
		for b_index in range(len(batteries)):
			if c > batteries[b_index] and len(line) - i >= len(batteries) - b_index:
				batteries[b_index] = c
				for b_index2 in range(b_index + 1, len(batteries)):
					batteries[b_index2] = '0'
				break
	return int(''.join(batteries))

def solve_part_2(input_str: str, is_example_input: bool) -> str:
	max_sum = 0
	for line in input_str.splitlines():
		max_sum += get_max_joltage_part_2(line)
	return str(max_sum)


if __name__ == '__main__':
	solve_parts(year, day, solve_part_1, solve_part_2)
