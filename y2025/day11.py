from typing import Callable
from collections import defaultdict

from aoc import solve_parts

year, day = 2025, 11


def parse_input(input_str: str) -> dict[str, set[str]]:
	connections = defaultdict(set)
	for line in input_str.splitlines():
		parent, children = line.split(":", maxsplit=1)
		connections[parent] = set(children.strip().split(" "))
	return connections


def count_paths_to_end(start: str, end: str, connections: dict[str, set[str]],
					   cancel_arg: Callable[str, bool] = None) -> int:
	if cancel_arg is not None and cancel_arg(start): return 0
	return 1 if start == end else sum(count_paths_to_end(c, end, connections, cancel_arg) for c in connections[start])


def get_child_parent_direction(n1: str, n2: str, connections: dict[str, set[str]]) -> tuple[str, str] | None:
	nodes = [(n1, n2), (n2, n1)]
	sets = [{n1}, {n2}]
	while any(len(s) > 0 for s in sets) > 0:
		for i in range(len(nodes)):
			new_set = set()
			for parent in sets[i]:
				children = connections[parent]
				if nodes[i][1] in children:
					return nodes[i]
				new_set.update(children)
			sets[i] = new_set
	return None


def get_children(n: str, connections: dict[str, set[str]]) -> set[str]:
	children = set()
	worklist = {n}
	while len(worklist) > 0:
		for child in connections[worklist.pop()]:
			if child not in children:
				children.add(child)
				worklist.add(child)
	return children


def solve_part_1(input_str: str, is_example_input: bool) -> str:
	return str(count_paths_to_end("you", "out", parse_input(input_str)))


def solve_part_2(input_str: str, is_example_input: bool) -> str:
	connections = parse_input(input_str)
	reverse_connections = defaultdict(set)
	for (parent, children) in connections.items():
		for child in children:
			reverse_connections[child].add(parent)

	#Split search into three path counts, paths to first, paths between first and second and paths from second to end
	first, second = get_child_parent_direction("fft", "dac", connections)

	#Cancel search from first to second if node is not in second parents
	second_parents = get_children(second, reverse_connections)
	is_seconds_parent_or_self = lambda n: n != second and n not in second_parents

	count_first_to_start = count_paths_to_end(first, "svr", reverse_connections)
	count_second_to_end = count_paths_to_end(second, "out", connections)
	count_first_to_second = count_paths_to_end(first, second, connections, is_seconds_parent_or_self)

	return str(count_first_to_start * count_second_to_end * count_first_to_second)


if __name__ == '__main__':
	solve_parts(year, day, solve_part_1, solve_part_2)
