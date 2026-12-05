from aoc import solve_parts

year, day = 2026, 5

def apply_action(state:int, action:str) -> int:
	if action == "bksp":
		return state // 10
	elif action[0] == "/":
		return state // int(action[1:])
	elif action[0] == "*":
		return state * int(action[1:])
	elif "->" in action:
		parts = action.split("->")
		assert len(parts) == 2
		return int(str(state).replace(parts[0], parts[1]))
	elif action == "oct":
		return int(oct(state)[2:])
	else:
		return int(str(state) + action)

def numbers_with_n_actions(n:int, actions:list[str]) -> set[int]:
	numbers = {0}
	worklist = {0}
	for i in range(n):
		possible_new_numbers = {apply_action(number, action) for number in worklist for action in actions}
		worklist = possible_new_numbers.difference(numbers)
		numbers.update(worklist)
	return numbers

def all_possible_numbers(actions:list[str], max_number : int = 9999) -> set[int]:
	numbers = {0}
	worklist = {0}
	while len(worklist) > 0:
		possible_new_numbers = {apply_action(number, action) for number in worklist for action in actions}
		possible_new_numbers = {n for n in possible_new_numbers if n <= max_number}
		worklist = possible_new_numbers.difference(numbers)
		numbers.update(worklist)
	return numbers

def solve_part_1(input_str: str, is_example_input: bool) -> str:
	actions = [s.strip("\n []") for s in input_str.split(" ")]
	available_numbers = numbers_with_n_actions(3, actions)
	return str(sum(available_numbers))


def solve_part_2(input_str: str, is_example_input: bool) -> str:
	actions = [s.strip("\n []") for s in input_str.split(" ")]
	available_numbers = all_possible_numbers(actions)
	return str(sum(available_numbers))


if __name__ == '__main__':
	solve_parts(year, day, solve_part_1, solve_part_2)
