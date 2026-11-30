from aoc import solve_parts

year, day = 2025, 1

def get_rotation_value(line: str) -> int:
	if line[0] == 'L':
		return -int(line[1:])
	if line[0] == 'R':
		return +int(line[1:])
	assert False

def solve_part_1(input_str: str, is_example_input: bool) -> str:
	value = 50
	res = 0
	for line in input_str.splitlines():
		value += get_rotation_value(line)
		if value % 100 == 0:
			res += 1
	return str(res)


def solve_part_2(input_str: str, is_example_input: bool) -> str:
	value = 50
	res = 0
	for line in input_str.splitlines():
		rotation = get_rotation_value(line)

		# count for multiple rotations
		res += abs(rotation) // 100
		mod_rotation = rotation % 100 if rotation >= 0 else rotation % 100 - 100

		new_value = value + mod_rotation
		# count if passing 0
		if (value != 0) and (new_value < 0 or new_value > 100):
			res += 1

		# count if landing on zero
		value = new_value % 100
		if value == 0:
			res += 1
	return str(res)


if __name__ == '__main__':
	solve_parts(year, day, solve_part_1, solve_part_2)
