import heapq
from collections import deque

from aoc import solve_parts
from util.vec2 import Vec2

year, day = 2026, 10

path, crystal, robot, shelter= ('.','#','@','S')

def find_robot_shelter_pairs(grid:list[list[str]]) -> dict[Vec2, Vec2]:
	robot_positions = find_object_positions(grid, robot)
	shelter_positions = find_object_positions(grid, shelter)
	if len(robot_positions) != len(shelter_positions):
		raise ValueError(f"Number of robots ({len(robot_positions)}) does not match number of shelters ({len(shelter_positions)})")
	pairs = {}
	for robot_pos in robot_positions:
		for shelter_pos in shelter_positions:
			if find_path(grid, robot_pos, shelter_pos) is not None:
				pairs[robot_pos] = shelter_pos
	assert len(pairs) == len(robot_positions), "Not all robots have a path to a shelter"
	assert len(set(pairs.values())) == len(robot_positions), "Not all shelters are unique"
	return pairs

def find_object_positions(grid:list[list[str]], obj:str) -> set[Vec2]:
	positions = set()
	for y, row in enumerate(grid):
		for x, cell in enumerate(row):
			if cell == obj:
				positions.add(Vec2(x, y))
	return positions

def get_neighbor_paths(grid:list[list[str]], pos:Vec2) -> set[Vec2]:
	if grid[pos.y][pos.x] == crystal:
		raise ValueError(f"Position {pos} is not a valid path in the grid")
	neighbors = set()
	for d in [Vec2(0,1), Vec2(1,0), Vec2(0,-1), Vec2(-1,0)]:
		neighbor_pos = pos + d
		if grid[neighbor_pos.y][neighbor_pos.x] != crystal:
			neighbors.add(neighbor_pos)
	return neighbors

def find_path(grid:list[list[str]], start:Vec2, end:Vec2, visited: set|None=None) -> list[Vec2]|None:
	if start == end:
		return []

	for neighbor in get_neighbor_paths(grid, start):
		if visited is None:
			visited = {start}
		elif neighbor in visited:
			continue
		sub_path = find_path(grid, neighbor, end, visited | {neighbor})
		if sub_path is not None:
			return [neighbor] + sub_path
	return None

def build_shelter_distance_table(grid:list[list[str]], shelters: set[Vec2]) -> dict[int, int]:
	distance_table : dict[int,int]= {}
	for shelter_pos in shelters:
		shelter_int = shelter_pos.y * len(grid[0]) + shelter_pos.x
		distance_table[shelter_int] = 0
		open = deque([shelter_int])
		while len(open) > 0:
			current_int = open.popleft()
			current_distance = distance_table[current_int]
			for neighbor in get_neighbor_paths(grid, Vec2(current_int % len(grid[0]), current_int // len(grid[0]))):
				neighbor_int = neighbor.y * len(grid[0]) + neighbor.x
				if neighbor_int not in distance_table:
					distance_table[neighbor_int] = current_distance + 1
					open.append(neighbor_int)
	return distance_table


def find_shortest_shared_path_length(grid:list[list[str]], pairs: dict[Vec2, Vec2]) -> int|None:
	is_walkable = lambda pos: grid[pos.y][pos.x] != crystal
	next_pos = lambda t,dir: tuple((rv + dir) if is_walkable(rv + dir) else rv for rv in t)
	get_max_estimate = lambda t: max(shelter_distance_dict[rv.y * len(grid[0]) + rv.x] for rv in t)

	shelter_distance_dict = build_shelter_distance_table(grid, set(pairs.values()))
	robot_tuple = tuple(rv for rv in pairs)

	counter = 0
	visited = {robot_tuple:0}
	open = [(0+get_max_estimate(robot_tuple), counter, robot_tuple)]
	while len(open) > 0:
		priority, _, current = heapq.heappop(open)
		if get_max_estimate(current) == 0:
			return visited[current]

		current_path = visited[current]
		for dir in [Vec2(0,1), Vec2(1,0), Vec2(0,-1), Vec2(-1,0)]:
			next_positions = next_pos(current, dir)
			if next_positions in visited and visited[next_positions] <= current_path + 1:
				continue
			visited[next_positions] = current_path + 1
			priority = visited[next_positions] + get_max_estimate(next_positions)
			counter += 1
			heapq.heappush(open, (priority, counter, next_positions))
	return None


def solve_part_1(input_str: str, is_example_input: bool) -> str:
	#looking at the input, robots are seperated, so each robot has exactly one shelter.
	product = 1
	for map_str in input_str.split('\n\n'):
		map = [list(line.strip()) for line in map_str.splitlines()]
		pairs = find_robot_shelter_pairs(map)
		product *= sum(len(find_path(map, robot_pos, shelter_pos) or []) for robot_pos, shelter_pos in pairs.items())
	return str(product)


def solve_part_2(input_str: str, is_example_input: bool) -> str:
	product = 1
	for map_str in input_str.split('\n\n'):
		map = [list(line.strip()) for line in map_str.splitlines()]
		pairs = find_robot_shelter_pairs(map)
		product *= find_shortest_shared_path_length(map, pairs) or 1
	return str(product)


if __name__ == '__main__':
	solve_parts(year, day, solve_part_1, solve_part_2)
