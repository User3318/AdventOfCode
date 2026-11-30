from aoc import solve_parts

year, day = 2025, 4

paper = '@'
empty = '.'

neighbor_positions = {(x, y) for x in range(-1, 2) for y in range(-1, 2) if not (x == 0 and y == 0)}

def input_str_to_map_dict(input_str: str) -> dict[tuple[int, int], int]:
	input_map = dict()
	for y, row in enumerate(input_str.splitlines()):
		for x, char in enumerate(row):
			if char == paper:
				input_map[(x, y)] = 1
	return input_map

def get_neighbor_count(pos: tuple[int, int], map_dict: dict[tuple[int, int], int]) -> int:
	pos_x, pos_y = pos

	count = 0
	for (x, y) in neighbor_positions:
		count += map_dict.get((pos_x + x, pos_y + y), 0)
	return count

def solve_part_1(input_str: str, is_example_input: bool) -> str:
	map_dict = input_str_to_map_dict(input_str)

	count = 0
	for pos, value in map_dict.items():
		if get_neighbor_count(pos, map_dict) < 4:
			count += 1
	return str(count)


def solve_part_2(input_str: str, is_example_input: bool) -> str:
	map_dict = input_str_to_map_dict(input_str)

	count = 0
	neighbor_count_dict = {pos: get_neighbor_count(pos, map_dict) for pos in map_dict}
	worklist = set(map_dict.keys())
	while len(worklist) > 0:
		pos = worklist.pop()
		if neighbor_count_dict[pos] >= 4: continue

		#Remove paper roll
		count += 1
		neighbor_count_dict.pop(pos)

		#Update roll counts of neighbors and add to worklist
		for x, y in neighbor_positions:
			neighbor_pos = (pos[0] + x, pos[1] + y)
			if neighbor_pos in neighbor_count_dict:
				neighbor_count_dict[neighbor_pos] -= 1
				worklist.add(neighbor_pos)
	return str(count)


if __name__ == '__main__':
	solve_parts(year, day, solve_part_1, solve_part_2)
