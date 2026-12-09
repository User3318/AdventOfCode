from aoc import solve_parts
from util.vec2 import Vec2

year, day = 2026, 9

import sys
sys.setrecursionlimit(100_000)

neighbor_dirs = [Vec2(0, -1), Vec2(0, 1), Vec2(-1, 0), Vec2(1, 0)]

obstacle = '#'
damage = '.'
traceV, traceH = '|', '-'
cornerDR, cornerDL, cornerUR, cornerUL = 'F', '7', 'L', 'J'
base_print_times = {traceV:2, traceH:3, cornerDR:5, cornerDL:7, cornerUR:11, cornerUL:13}
direction_dict = {obstacle: set(),
				  traceV: {Vec2(0, -1), Vec2(0, 1)}, traceH: {Vec2(-1, 0), Vec2(1, 0)},
				  cornerDR: {Vec2(1, 0), Vec2(0, 1)}, cornerDL: {Vec2(-1, 0), Vec2(0, 1)},
				  cornerUR: {Vec2(1, 0), Vec2(0, -1)}, cornerUL: {Vec2(-1, 0), Vec2(0, -1)}}

def parse_board(input_str: str) -> list[list[str]]:
	board = []
	for line in input_str.splitlines():
		if any(c not in (obstacle, damage, traceV, traceH, cornerDR, cornerDL, cornerUR, cornerUL) for c in line):
			raise ValueError(f"Invalid character in input: {line}")
		board.append([obstacle] + list(line) + [obstacle])
	#pad with obstacles
	cols = len(board[0])
	board.insert(0, [obstacle] * cols)
	board.append([obstacle] * cols)
	return board

def calculate_print_cost(board: list[list[str]]) -> int:
	cost = 0
	for y in range(1, len(board) - 1):
		for x in range(1, len(board[0]) - 1):
			if board[y][x] in base_print_times:
				base_cost = base_print_times[board[y][x]]
				position_factor = 1 + (y-1) + (x-1)*1000
				cost += base_cost * position_factor
	return cost

def get_total_trace_count(board: list[list[str]]) -> int:
	return sum(1 for row in board for c in row if c != obstacle)

def get_possible_traces(board: list[list[str]], pos: Vec2) -> set[str]:
	neighbors = {dir: board[(pos + dir).y][(pos + dir).x] for dir in neighbor_dirs}
	required_traces = {dir for dir, char in neighbors.items() if char in direction_dict and (-dir) in direction_dict[char]}
	forbidden_traces = {dir for dir, char in neighbors.items() if char in direction_dict and (-dir) not in direction_dict[char]}

	traces = set()
	for char, dirs in direction_dict.items():
		if len(dirs) != 2: continue
		if required_traces.issubset(dirs) and forbidden_traces.isdisjoint(dirs):
			traces.add(char)
	return traces

def deduct_traces(input_board: list[list[str]], last_trace: Vec2|None=None, total_trace_count: int=-1) -> list[list[str]]|None:
	board = [row.copy() for row in input_board]
	total_trace_count = total_trace_count if total_trace_count > -1 else get_total_trace_count(board)
	worklist = [Vec2(x, y) for y in range(1, len(board) - 1) for x in range(1, len(board[0]) - 1) if board[y][x] is damage] if last_trace is None else [last_trace + d for d in neighbor_dirs if board[(last_trace + d).y][(last_trace + d).x] is damage]
	while len(worklist) > 0:
		pos = worklist.pop(0)
		trace = board[pos.y][pos.x]
		if trace is not damage:
			continue

		possible_traces = get_possible_traces(board, pos)
		if len(possible_traces) == 0:
			return None
		if len(possible_traces) == 1:
			board[pos.y][pos.x] = possible_traces.pop()
			if completes_subcircuit(board, pos, total_trace_count):
				return None
			worklist.extend(pos + dir for dir in neighbor_dirs if board[(pos + dir).y][(pos + dir).x] is damage)
	return board

def completes_subcircuit(board: list[list[str]], pos: Vec2|None, total_trace_count: int) -> bool:
	if pos is None: return False
	total_trace_count = total_trace_count if total_trace_count > -1 else get_total_trace_count(board)
	open = {pos}
	visited = {pos}
	while len(open) > 0:
		current = open.pop()
		for dir in direction_dict[board[current.y][current.x]]:
			neighbor = current + dir
			if board[neighbor.y][neighbor.x] in (damage, obstacle):
				return False
			if neighbor not in visited and (-dir) in direction_dict[board[neighbor.y][neighbor.x]]:
				visited.add(neighbor)
				open.add(neighbor)
	return len(visited) != total_trace_count

def repair_board(input_board: list[list[str]], last_trace: Vec2|None = None, total_trace_count: int=-1) -> list[list[str]]|None:
	total_trace_count = total_trace_count if total_trace_count > -1 else get_total_trace_count(input_board)
	if completes_subcircuit(input_board, last_trace, total_trace_count):
		return None
	board = deduct_traces(input_board, last_trace, total_trace_count)
	if board is None:
		return None

	worklist = [Vec2(x, y) for y in range(1, len(board) - 1) for x in range(1, len(board[0]) - 1) if board[y][x] is damage]
	if len(worklist) == 0:
		return board

	worklist_traces = [(pos, get_possible_traces(board, pos)) for pos in worklist]
	best_guess = min(worklist_traces, key=lambda x: len(x[1]), default=None)
	assert best_guess is not None, "No damage positions found, but worklist is not empty"
	pos, possible_traces = best_guess
	for trace in possible_traces:
		board[pos.y][pos.x] = trace
		repaired_board = repair_board(board, pos, total_trace_count)
		if repaired_board is not None:
			return repaired_board
		board[pos.y][pos.x] = damage
	return None


def solve_part_1(input_str: str, is_example_input: bool) -> str:
	board = parse_board(input_str)
	board = deduct_traces(board)
	assert board is not None, "Could not deduct required traces"
	return str(calculate_print_cost(board))

def solve_part_2(input_str: str, is_example_input: bool) -> str:
	board = parse_board(input_str)
	board = repair_board(board)
	assert board is not None, "Could not repair the board"
	return str(calculate_print_cost(board))


if __name__ == '__main__':
	solve_parts(year, day, solve_part_1, solve_part_2)
