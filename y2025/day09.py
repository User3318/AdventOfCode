from aoc import solve_parts
from util.vec2 import Vec2

year, day = 2025, 9


def parse_red_tiles(input_str: str) -> list[Vec2]:
	tiles = []
	for line in input_str.splitlines():
		x, y = line.split(",")
		rt = Vec2(int(x), int(y))
		tiles.append(rt)
	return tiles


def solve_part_1(input_str: str, is_example_input: bool) -> str:
	red_tiles = parse_red_tiles(input_str)
	max_area = 0
	for rt in red_tiles:
		for rt2 in red_tiles:
			if rt == rt2: continue

			diff = abs(rt - rt2)
			area = (diff.x + 1) * (diff.y + 1)
			if area > max_area:
				max_area = area
	return str(max_area)


def is_box_valid(box_index: tuple[int, int], connections: list[tuple[Vec2, Vec2]]) -> bool:
	box_max = Vec2(max(connections[i][0].x for i in box_index), max(connections[i][0].y for i in box_index))
	box_min = Vec2(min(connections[i][0].x for i in box_index), min(connections[i][0].y for i in box_index))

	for c1, c2 in connections:
		if c1.x == c2.x and box_max.x > c1.x > box_min.x:
			if max(c1.y, c2.y) > box_min.y and min(c1.y, c2.y) < box_max.y:
				return False
		if c1.y == c2.y and box_max.y > c1.y > box_min.y:
			if max(c1.x, c2.x) > box_min.x and min(c1.x, c2.x) < box_max.x:
				return False
	return True


def solve_part_2(input_str: str, is_example_input: bool) -> str:
	red_tiles = parse_red_tiles(input_str)
	red_tile_connections = [connection for connection in zip(red_tiles, red_tiles[1:] + red_tiles[:1])]

	n = len(red_tiles)
	max_area = 1
	for i in range(n):
		for j in range(i + 1, n):
			diff = abs(red_tiles[i] - red_tiles[j])
			area = (diff.x + 1) * (diff.y + 1)
			if area > max_area and is_box_valid((i, j), red_tile_connections):
				max_area = area
	return str(max_area)


if __name__ == '__main__':
	solve_parts(year, day, solve_part_1, solve_part_2)
