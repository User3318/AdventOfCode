from aoc import solve_parts

year, day = 2025, 8


def parse_coordinates(input_str: str) -> set[tuple[int, int, int]]:
	coordinates = set()
	for line in input_str.splitlines():
		coordinates.add(tuple(map(int, line.split(",")[:3])))
	return coordinates


def get_connections_sorted_by_distance(coordinates: set[tuple[int, int, int]]) -> list[
	tuple[tuple[int, int, int], tuple[int, int, int]]]:
	connections = set()
	for c1 in coordinates:
		for c2 in coordinates:
			if c1 != c2:
				connection = (c1, c2) if c1 < c2 else (c2, c1)
				connections.add(connection)
	return sorted(connections, key=lambda c: sum((a_i - b_i) ** 2 for a_i, b_i in zip(c[0], c[1])))


def apply_connection(connection: tuple, groups: list[set]) -> None:
	c1_group = {connection[0]}
	c2_group = {connection[1]}
	for g in groups:
		if connection[0] in g: c1_group = g
		if connection[1] in g: c2_group = g
	if c1_group in groups: groups.remove(c1_group)
	if c2_group in groups: groups.remove(c2_group)
	groups.append(c1_group.union(c2_group))


def solve_part_1(input_str: str, is_example_input: bool) -> str:
	n = 10 if is_example_input else 1000
	coordinates = parse_coordinates(input_str)
	n_shortest_connections = get_connections_sorted_by_distance(coordinates)[:n]

	groups = []
	for connection in n_shortest_connections:
		apply_connection(connection, groups)

	sizes = sorted([len(s) for s in groups], reverse=True)
	sizes += [1 for _ in range(sum(sizes), len(coordinates))]
	res = sizes[0] * sizes[1] * sizes[2]
	return str(res)


def solve_part_2(input_str: str, is_example_input: bool) -> str:
	coordinates = parse_coordinates(input_str)
	connections = get_connections_sorted_by_distance(coordinates)

	groups = []
	for connection in connections:
		apply_connection(connection, groups)

		if len(groups) == 1 and len(groups[0]) == len(coordinates):
			return str(connection[0][0] * connection[1][0])
	return NotImplemented


if __name__ == '__main__':
	solve_parts(year, day, solve_part_1, solve_part_2)
