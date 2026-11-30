from collections import defaultdict

from aoc import solve_parts

year, day = 2025, 7

location = "S"
empty = "."
splitter = "^"

def parse_input(input_str: str) -> tuple[tuple[int,int], set[tuple[int,int]]]:
	start_pos, splitters = None, set()
	for y, line in enumerate(input_str.splitlines()):
		for x, c in enumerate(line):
			if c == location:
				start_pos = (x, y)
			elif c == splitter:
				splitters.add((x, y))
	return start_pos, splitters

def solve_part_1(input_str: str, is_example_input: bool) -> str:
	start_pos, splitters = parse_input(input_str)

	count = 0
	beams = {start_pos[0]}
	for y in range(1, input_str.count("\n") + 1):
		new_beams = set()
		for beam in beams:
			if (beam, y) not in splitters:
				new_beams.add(beam)
				continue

			count += 1
			new_beams.add(beam - 1)
			new_beams.add(beam + 1)
		beams = new_beams
	return str(count)


def solve_part_2(input_str: str, is_example_input: bool) -> str:
	start_pos, splitters = parse_input(input_str)

	beams = {start_pos[0]: 1}
	for y in range(1, input_str.count("\n") + 1):
		new_beams = defaultdict(int)
		for beam, n in beams.items():
			if (beam, y) not in splitters:
				new_beams[beam] += n
				continue

			new_beams[beam - 1] += n
			new_beams[beam + 1] += n
		beams = new_beams
	return str(sum(beams.values()))


if __name__ == '__main__':
	solve_parts(year, day, solve_part_1, solve_part_2)
