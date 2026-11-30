from aoc import solve_parts

year, day = 2025, 5

def get_fresh_ranges_and_list(input_str: str) -> tuple[list[tuple[int, int]], list[int]]:
	fresh_ranges_str, ingredients_str = input_str.split("\n\n")

	fresh_ranges = [(int(r[:r.index("-")]), int(r[r.index("-") + 1:])) for r in fresh_ranges_str.splitlines()]
	ingredients = [int(i) for i in ingredients_str.splitlines()]
	return fresh_ranges, ingredients

def solve_part_1(input_str: str, is_example_input: bool) -> str:
	fresh_ranges, ingredients = get_fresh_ranges_and_list(input_str)

	count = 0
	for ingredient in ingredients:
		if any(r1 <= ingredient <= r2 for (r1, r2) in fresh_ranges):
			count += 1
	return str(count)


def solve_part_2(input_str: str, is_example_input: bool) -> str:
	fresh_ranges, _ = get_fresh_ranges_and_list(input_str)

	fresh_list = [fresh_ranges[0]]
	for new_start, new_end in fresh_ranges:
		for i in range(0, len(fresh_list)):
			old_start, old_end = fresh_list[i]
			if new_start > old_end:  # if new item starts after old item ends, skip until added after last item
				if i != len(fresh_list) - 1: continue
				fresh_list.append((new_start, new_end))
				break

			if new_end < old_start:  # if new item end is before old start, add item
				fresh_list.insert(i, (new_start, new_end))
				i -= 1
				break

			#if new item intersects with next item, merge ranges
			merged_first, merged_last = (min(new_start, old_start), max(new_end, old_end))
			if i + 1 < len(fresh_list) and fresh_list[i + 1][0] - merged_last <= 1:  #next range can be combined
				_, merged_last = fresh_list.pop(i + 1)
			fresh_list[i] = (merged_first, merged_last)
			break

	count = 0
	for (start, end) in fresh_list:
		count += end - start + 1
	return str(count)


if __name__ == '__main__':
	solve_parts(year, day, solve_part_1, solve_part_2)
