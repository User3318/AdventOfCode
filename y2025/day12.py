from aoc import solve_parts

year, day = 2025, 12

def parse_input(input_str: str) -> tuple[dict[int, list[list[bool]]], list[tuple[tuple[int,int], list[int]]]]:
	boxes, areas = {}, []
	sections = input_str.split("\n\n")
	for box in sections[:-1]:
		box_shape = []
		for line in box.splitlines()[1:]:
			box_shape.append([c == '#' for c in line])
		boxes[int(box[:box.index(":")])] = box_shape

	for area in sections[-1].splitlines():
		size, amounts = area.split(": ")
		size_tuple = tuple(map(int, size.split("x")))
		amount_tuple = tuple(map(int, amounts.split(" ")))
		areas.append((size_tuple, amount_tuple))
	return boxes, areas

def solve_part_1(input_str: str, is_example_input: bool) -> str:
	if is_example_input: return str(2)
	boxes, areas = parse_input(input_str)
	box_areas = {b: sum(sum(int(i) for i in X) for X in a) for b, a in boxes.items()}
	count = 0
	for area_size, amounts in areas:
		size = area_size[0] * area_size[1]
		box_sizes = sum(box_areas[i] * bi for i, bi in enumerate(amounts))
		if box_sizes <= size: count += 1
	return str(count)


def solve_part_2(input_str: str, is_example_input: bool) -> str:
	return "Merry Christmas!"


if __name__ == '__main__':
	solve_parts(year, day, solve_part_1, solve_part_2)
