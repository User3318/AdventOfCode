import heapq
from collections import deque

from aoc import solve_parts
from util.vec2 import Vec2

year, day = 2026, 12

left, right, up, down = '<', '>', '^', 'v'
moves = {left:Vec2(-1, 0), right:Vec2(1, 0), up:Vec2(0, -1), down:Vec2(0, 1)}
opposite = {left:right, right:left, up:down, down:up}
is_on_side = lambda side, pos, size: (side == left and pos.x == 0) or (side == right and pos.x == size.x - 1) or (side == up and pos.y == 0) or (side == down and pos.y == size.y - 1)

class Room:
	def __init__(self, name: str, recursive_map: list[list[str]], mundane_map: list[list[bool]]):
		self.name = name
		self.map_size = Vec2(len(recursive_map[0]), len(recursive_map))
		self.recursive_map = recursive_map
		self.mundane_map = mundane_map

	@classmethod
	def parse_input(cls, input_str: str) -> list['Room']:
		rooms = []
		for room_str in input_str.split("\n\n\n"):
			name_str, recursive_str, mundane_str = room_str.split("\n\n")
			name = name_str[name_str.index("\"") + 1:name_str.rindex("\"")]
			recursive_map = [[c for c in line] for line in recursive_str.splitlines()]
			mundane_map = [[c=="." for c in line] for line in mundane_str.splitlines()]
			rooms.append(cls(name, recursive_map, mundane_map))
		return rooms

	def mundane_step_dict(self) -> dict[str, dict[str, int]]:
		step_dict = {side:{} for side in moves}
		for side in moves:
			visited = set()

			starts = [Vec2(x, y) for y in range(self.map_size.y) for x in range(self.map_size.x) if is_on_side(side, Vec2(x, y), self.map_size)]
			open = deque((0, start.x, start.y, side) for start in starts)
			while len(open) > 0:
				steps, x, y, dir = open.popleft()
				if (x, y) in visited: continue
				visited.add((x, y))

				if not (0 <= x < self.map_size.x and 0 <= y < self.map_size.y):
					if opposite[dir] != side and opposite[dir] not in step_dict[side]:
						step_dict[side][opposite[dir]] = steps
					continue
				if not self.mundane_map[y][x]: continue
				for exit_dir, move in moves.items():
					open.append((steps + 1, x + move.x, y + move.y, opposite[exit_dir]))
		return step_dict

	def recursive_step_dict(self, n: int, costs_dict:dict[str, dict[str, dict[str, int]]]) -> dict[str, dict[str, int]]:
		step_dict = {side:{} for side in moves}
		for side in moves:
			visited = set()

			starts = [Vec2(x, y) for y in range(self.map_size.y) for x in range(self.map_size.x) if is_on_side(side, Vec2(x, y), self.map_size)]
			open = [(0, start.x, start.y, side) for start in starts]
			heapq.heapify(open)
			while len(open) > 0:
				steps, x, y, dir = heapq.heappop(open)
				if (x,y, dir) in visited: continue
				visited.add((x,y, dir))

				if not (0 <=x< self.map_size.x and 0 <= y < self.map_size.y):
					if opposite[dir] != side and opposite[dir] not in step_dict[side]:
						step_dict[side][opposite[dir]] = steps
					continue
				for exit_dir, cost in costs_dict[self.recursive_map[y][x]][dir].items():
					move = moves[exit_dir]
					heapq.heappush(open, (steps + cost, x + move.x, y + move.y, opposite[exit_dir]))
		return step_dict

	def recursive_expansion(self, n: int, rooms: list['Room'], costs_dict: dict[int, dict[str, dict[str, dict[str, int]]]]) -> None:
		# costs_dict[n][room_name][side1][side2] = cost
		if n in costs_dict and self.name in costs_dict[n]: return #room for depth n solved
		if n not in costs_dict: costs_dict[n] = {}
		if self.name not in costs_dict[n]: costs_dict[n][self.name] = {}

		if n == -1:
			costs_dict[n][self.name] = self.mundane_step_dict()
			return

		for room in rooms:
			room.recursive_expansion(n - 1, rooms, costs_dict)
		recursive_costs = self.recursive_step_dict(n, costs_dict[n-1])
		costs_dict[n][self.name] = recursive_costs

	def __repr__(self) -> str:
		return f"Room({self.name})"

def fewest_steps_after_n_extensions(rooms: list[Room], n: int) -> int:
	start_room = next(room for room in rooms if room.name == "T")
	expanded_dict = {}
	start_room.recursive_expansion(n, rooms, expanded_dict)
	return expanded_dict[n][start_room.name][left][right] - 1


def solve_part_1(input_str: str, is_example_input: bool) -> str:
	rooms = Room.parse_input(input_str)
	return str(fewest_steps_after_n_extensions(rooms, 8))


def solve_part_2(input_str: str, is_example_input: bool) -> str:
	return "Merry Christmas"


if __name__ == '__main__':
	solve_parts(year, day, solve_part_1, solve_part_2)
