from asyncio.events import new_event_loop
from math import sqrt
from multiprocessing.spawn import old_main_modules

from aoc import solve_parts
from util.vec2 import Vec2

year, day = 2026, 6

class LightGrid:
	def __init__(self, connection_dict: dict[int, set[int]]):
		self.connection_dict = connection_dict
		self.grid : dict[Vec2, int] = {}
		self.light_positions: dict[int, Vec2] = {}

	def place_light(self, light_id: int, position: Vec2):
		if position in self.grid:
			raise ValueError(f"Position {position} is already occupied by light {self.grid[position]}")
		self.grid[position] = light_id
		self.light_positions[light_id] = position

	def neighbor_positions(self, position: Vec2, min: Vec2, max: Vec2) -> list[Vec2]:
		neighbors = []
		for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
			neighbor_pos = Vec2(position.x + dx, position.y + dy)
			if min.x <= neighbor_pos.x <=max.x and min.y <= neighbor_pos.y <= max.y:
				neighbors.append(neighbor_pos)
		return neighbors

	def get_pos(self, light_id: int) -> Vec2:
		return self.light_positions[light_id]

	def has_light(self, position: Vec2) -> bool:
		return position in self.grid

	def get_light(self, position: Vec2) -> int:
		return self.grid[position]

	def clear(self) -> dict[int, Vec2]:
		old_light_positions = self.light_positions.copy()
		self.grid.clear()
		self.light_positions.clear()
		return old_light_positions

	def flipY(self):
		old_light_positions = self.clear()
		max_y, min_y = max(pos.y for pos in old_light_positions.values()), min(pos.y for pos in old_light_positions.values())
		for light_id, pos in old_light_positions.items():
			new_pos = Vec2(pos.x, max_y - (pos.y - min_y))
			self.place_light(light_id, new_pos)

	def flipX(self):
		old_light_positions = self.clear()
		max_x, min_x = max(pos.x for pos in old_light_positions.values()), min(pos.x for pos in old_light_positions.values())
		for light_id, pos in old_light_positions.items():
			new_pos = Vec2(max_x - (pos.x - min_x), pos.y)
			self.place_light(light_id, new_pos)

	def rotate(self):
		old_light_positions = self.clear()
		max_x, min_x = max(pos.x for pos in old_light_positions.values()), min(pos.x for pos in old_light_positions.values())
		max_y, min_y = max(pos.y for pos in old_light_positions.values()), min(pos.y for pos in old_light_positions.values())
		for light_id, pos in old_light_positions.items():
			new_pos = Vec2(max_y - (pos.y - min_y) + min_x, pos.x - min_x + min_y)
			self.place_light(light_id, new_pos)

	def shift_grid(self, shift: Vec2):
		old_light_positions = self.clear()
		for light_id, pos in old_light_positions.items():
			new_pos = pos + shift
			self.place_light(light_id, new_pos)

	def __repr__(self):
		return f"LightGrid({self.connection_dict.keys()})"

def parse_connection_dict(input_str: str) -> dict[int, set[int]]:
	connection_dict: dict[int, set[int]] = {}
	for line in input_str.splitlines():
		light_id, connection_ids = line.strip().split("-")
		connection_dict[int(light_id)] = {int(conn_id) for conn_id in connection_ids.split(",")}
	for light_id, connections in connection_dict.copy().items():
		for conn_id in connections:
			if conn_id not in connection_dict:
				connection_dict[conn_id] = set()
			connection_dict[conn_id].add(light_id)
	return connection_dict

def find_center(connection_dict: dict[int, set[int]]) -> int:
	# center is the light that is the farthest away from all corners
	corners = [light_id for light_id, connections in connection_dict.items() if len(connections) == 2]

	visited_lights = set()
	current_lights = set(corners)
	while len(current_lights) > 1:
		next_lights : dict[int, int] = {}

		for light_id in current_lights:
			visited_lights.add(light_id)
			for conn_id in connection_dict[light_id]:
				if conn_id not in visited_lights:
					if conn_id not in next_lights:
						next_lights[conn_id] = 0
					next_lights[conn_id] += 1
					if next_lights[conn_id] == 4:
						return conn_id
		current_lights = next_lights.keys()
	raise ValueError("No center found in the connection dictionary")

def populate_light_grid(lg: LightGrid):
	corners = {light_id for light_id, connections in lg.connection_dict.items() if len(connections) == 2}
	edges = {light_id for light_id, connections in lg.connection_dict.items() if len(connections) == 3}
	outside = corners.union(edges)
	side_length = int(sqrt(len(lg.connection_dict))) - 1
	minV, maxV = Vec2(0,0), Vec2(side_length, side_length)

	# Place outside.
	prev : int = list(corners)[0]
	lg.place_light(prev,minV)
	curr : int = list(lg.connection_dict[prev])[0]
	while curr not in lg.light_positions:
		prev_pos = lg.get_pos(prev)
		neighbor_coords = lg.neighbor_positions(prev_pos, minV, maxV)
		edge_coords = [coord for coord in neighbor_coords if coord.x in (minV.x, maxV.x) or coord.y in (minV.y, maxV.y)]
		possible_coords = [coord for coord in edge_coords if not lg.has_light(coord)]
		if len(possible_coords) == 0:
			print(neighbor_coords, edge_coords, possible_coords, minV, maxV, prev_pos)
			raise ValueError(f"No available edge coordinates to place light {curr} from previous light {prev}")

		lg.place_light(curr, possible_coords[0])
		next_outside_light = [l for l in lg.connection_dict[curr] if l in outside and l not in lg.light_positions]
		if len(next_outside_light) == 0: break
		prev, curr = curr, next_outside_light[0]

	inside = set(lg.connection_dict.keys()).difference(outside)
	for y in range(1, maxV.y - 1):
		for x in range(1, maxV.x - 1):
			pos = Vec2(x, y)
			neighbor_pos = lg.neighbor_positions(pos, minV, maxV)
			placed_neighbors = [lg.get_light(n) for n in neighbor_pos if lg.has_light(n)]
			light_for_pos = inside.intersection(*[lg.connection_dict[n] for n in placed_neighbors])
			if len(light_for_pos) == 1:
				lg.place_light(light_for_pos.pop(), pos)
				inside.remove(lg.get_light(pos))
			else:
				raise ValueError(f"Ambiguous or missing light for position {pos}. Placed neighbors: {placed_neighbors}, possible lights: {light_for_pos}")

def orient_light_grid(lg: LightGrid, orientation_fixpoints: dict[int, Vec2]):
	def get_diffs():
		light_pairs = [(l1,l2) for l1 in orientation_fixpoints for l2 in orientation_fixpoints if l1 < l2]
		return [(lg.get_pos(l1)- lg.get_pos(l2), orientation_fixpoints[l1] - orientation_fixpoints[l2]) for (l1,l2) in light_pairs]

	if any(abs(o.x) != abs(g.x) or abs(o.y) != abs(g.y) for o,g in get_diffs()):
		lg.rotate()
	if all(o.x == -g.x for o,g in get_diffs()):
		lg.flipX()
	if all(o.y == -g.y for o,g in get_diffs()):
		lg.flipY()

	lg.shift_grid(orientation_fixpoints[1] - lg.get_pos(1))


def solve_part_1(input_str: str, is_example_input: bool) -> str:
	connection_dict : dict[int, set[int]] = parse_connection_dict(input_str)
	center = find_center(connection_dict)
	return str(center)


def solve_part_2(input_str: str, is_example_input: bool) -> str:
	connection_dict : dict[int, set[int]] = parse_connection_dict(input_str)
	light_grid = LightGrid(connection_dict)
	populate_light_grid(light_grid)

	orientation_fixpoints = {1:Vec2(11,20), 2:Vec2(10,22), 3: Vec2(12,20)} if is_example_input else {1:Vec2(47,30), 2:Vec2(29,59), 3: Vec2(56,35)}
	orient_light_grid(light_grid, orientation_fixpoints=orientation_fixpoints)

	target_light_id = 7 if is_example_input else 2026
	target_coords = light_grid.light_positions[target_light_id]
	return f"{target_coords.x},{target_coords.y}"


if __name__ == '__main__':
	solve_parts(year, day, solve_part_1, solve_part_2)
