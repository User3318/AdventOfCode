from math import isqrt

from aoc import solve_parts

year, day = 2026, 8

def parse_input(input_str: str) -> tuple[str, int, int]:
	kv_pairs = {splitted[0].strip():splitted[1].strip() for splitted in (line.split(':') for line in input_str.splitlines())}
	return kv_pairs['Seed'], int(kv_pairs['Password start']), int(kv_pairs['Password length'])

def predict_n(seed_len: int, index: int) -> int:
	delta = index - seed_len
	n = (isqrt(1 + 8 * delta) - 1) // 2
	return n + (n * (n + 1) // 2 < delta)

def predict_length(seed_len: int, n: int) -> int:
	return seed_len + n*(n+1)//2

def generate_password(seed: str, pw_start: int, pw_len: int) -> str:
	pw = seed
	n = 1
	while len(pw) < pw_start + pw_len - 1:
		suffix_to_add = pw[n-1:2*n-1]
		pw = pw + suffix_to_add[::-1]
		n += 1
	return pw[pw_start-1:pw_start+pw_len-1]

def find_original_index(seed_len: int, index: int) -> int:
    while index > seed_len:
        n = predict_n(seed_len, index)
        prev_len = predict_length(seed_len, n - 1)
        index = 2 * n - index + prev_len
    return index

def shortcut_password_generation(seed: str, pw_start: int, pw_len: int) -> str:
	pw = ""
	for i in range(pw_start, pw_start+pw_len):
		original_index = find_original_index(len(seed), i)
		pw += seed[original_index-1]
	return pw

def solve_part_1(input_str: str, is_example_input: bool) -> str:
	seed, pw_start, pw_len = parse_input(input_str)
	return shortcut_password_generation(seed, pw_start, pw_len)

def solve_part_2(input_str: str, is_example_input: bool) -> str:
	seed, pw_start, pw_len = parse_input(input_str)
	start_offset = 100000000000000
	return shortcut_password_generation(seed, pw_start+start_offset, pw_len)


if __name__ == '__main__':
	solve_parts(year, day, solve_part_1, solve_part_2)
