from aoc import solve_parts

year, day = 2026, 3

tree = "#"
ground = "."

def count_aligned_tree_squares(tree_set: set[tuple[int, int]], tree: tuple[int,int], size: tuple[int, int]) -> set:
	tree_squares = set()
	y,x = tree
	max_square_size = min(size[0]-y, size[1]-x)
	for s in range(1,max_square_size):
		tree_positions = (tree, (y, x+s), (y+s, x), (y+s, x+s))
		if all((pos in tree_set) for pos in tree_positions):
			tree_squares.add(tree_positions)
	return tree_squares

def count_tree_squares_with_rotation(tree_set: set[tuple[int, int]], tree: tuple[int,int], size: tuple[int, int]) -> set:
	y,x = tree
	tree_squares = set()
	for y_s in range(size[0]-y):
		for x_s in range(size[1]-x):
			other_tree_pos = ((y,x),(y+y_s, x+x_s), (y+y_s+x_s, x+x_s-y_s), (y+x_s, x-y_s))
			other_tree_pos = tuple(sorted(other_tree_pos))
			if all((pos in tree_set) for pos in other_tree_pos):
				if y_s == 0 and x_s == 0: continue
				tree_squares.add(other_tree_pos)
	return tree_squares

def count_tree_squares(tree_set: set[tuple[int, int]], size: tuple[int, int], square_finder) -> int:
	tree_squares = set()
	for tree in tree_set:
		tree_squares.update(square_finder(tree_set, tree, size))
	return len(tree_squares)

def solve_part_1(input_str: str, is_example_input: bool) -> str:
	tree_set = {(y, x) for y, line in enumerate(input_str.splitlines()) for x, c in enumerate(line) if c == tree}
	map_size = (len(input_str.splitlines()), len(input_str.splitlines()[0]))
	return str(count_tree_squares(tree_set, map_size, count_aligned_tree_squares))


def solve_part_2(input_str: str, is_example_input: bool) -> str:
	tree_set = {(y, x) for y, line in enumerate(input_str.splitlines()) for x, c in enumerate(line) if c == tree}
	map_size = (len(input_str.splitlines()), len(input_str.splitlines()[0]))
	return str(count_tree_squares(tree_set, map_size, count_tree_squares_with_rotation))


if __name__ == '__main__':
	solve_parts(year, day, solve_part_1, solve_part_2)
