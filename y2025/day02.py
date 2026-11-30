from aoc import solve_parts

year, day = 2025, 2

def is_invalid_id_part_1(s: str) -> bool:
	return s[:len(s) // 2] == s[len(s) // 2:]

def solve_part_1(input_str: str, is_example_input: bool) -> str:
	res = 0
	for id_range in input_str.strip().split(","):
		start, end = id_range.split("-")
		for i in range(int(start), int(end) + 1):
			if is_invalid_id_part_1(str(i)):
				res += i
	return str(res)

def is_invalid_id_part_2(s: str) -> bool:
	for divided in range(2, len(s) + 1):
		if len(s) % divided != 0: continue
		div_size = len(s) // divided
		if all(s[:div_size] == s[div_size * i:div_size * (i + 1)] for i in range(1, divided)):
			return True
	return False

def solve_part_2(input_str: str, is_example_input: bool) -> str:
	res = 0
	for id_range in input_str.strip().split(","):
		start, end = id_range.split("-")
		for i in range(int(start), int(end) + 1):
			if is_invalid_id_part_2(str(i)):
				res += i
	return str(res)


if __name__ == '__main__':
	solve_parts(year, day, solve_part_1, solve_part_2)
