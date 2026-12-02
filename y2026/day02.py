from aoc import solve_parts

year, day = 2026, 2

waypoint_order = "roygbv"

def get_distance_dict() -> dict[str, int]:
	distance_dict = {}

	for i_s,waypoint_start in enumerate(waypoint_order):
		for i_e, waypoint_end in enumerate(waypoint_order):
			distance = i_e - i_s
			if distance <= 0:
				distance += len(waypoint_order)
			distance_dict[waypoint_start+waypoint_end] = distance
	return distance_dict

def get_distance(input_str: str, distance_dict: dict[str, int]) -> int:
	input_str = "r" + input_str
	sum = 0
	for i in range(len(input_str)-1):
		waypoint_pair = input_str[i:i+2]
		sum += distance_dict[waypoint_pair]
	return sum


def solve_part_1(input_str: str, is_example_input: bool) -> str:
	waypoint_distances = get_distance_dict()
	distance = get_distance(input_str.strip(), waypoint_distances)
	return str(distance)


def solve_part_2(input_str: str, is_example_input: bool) -> str:
	waypoint_distances = get_distance_dict()

	program = ""
	for wp in sorted(waypoint_order, key=lambda wp: waypoint_distances["r"+wp], reverse=True):
		program += wp * input_str.count(wp)
	distance = get_distance(program, waypoint_distances)
	return str(distance)


if __name__ == '__main__':
	solve_parts(year, day, solve_part_1, solve_part_2)
