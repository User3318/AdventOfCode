import numpy as np
from scipy.optimize import LinearConstraint, Bounds, milp

from aoc import solve_parts

year, day = 2025, 10


class Machine:
	on, off = "#", "."

	def __init__(self, indicators: list[bool], buttons: list[list[int]], joltage: list[int]) -> None:
		self.indicators = indicators
		self.buttons = buttons
		self.joltage = joltage

	@staticmethod
	def parse_from_line(input_str: str) -> "Machine":
		ind_str = input_str[input_str.find("[") + 1:input_str.rfind("]")]
		indicators = [c == Machine.on for c in ind_str]

		button_str = input_str[input_str.find("("):input_str.rfind(")") + 1]
		buttons = [[int(s) for s in b[1:-1].split(",")] for b in button_str.split(" ")]

		joltage_str = input_str[input_str.find("{") + 1:input_str.rfind("}")]
		joltage = [int(s) for s in joltage_str.split(",")]

		return Machine(indicators, buttons, joltage)


def parse_input(input_str: str) -> list[Machine]:
	machines = []
	for line in input_str.splitlines():
		machines.append(Machine.parse_from_line(line))
	return machines


def fewest_button_presses_to_match_indicators(machine: Machine) -> int:
	target_state = sum(machine.indicators[i] * 2 ** i for i in range(len(machine.indicators)))
	state_changes = [sum(2 ** bi for bi in b) for b in machine.buttons]

	worklist = [(0, 0)]
	visited = {worklist[0][0]}
	while len(worklist) > 0:
		state, state_count = worklist.pop(0)
		for state_change in state_changes:
			new_state = state ^ state_change
			if new_state == target_state:
				return state_count + 1

			if new_state not in visited:
				worklist.append((new_state, state_count + 1))
				visited.add(new_state)
	return -1


def fewest_button_presses_to_match_joltage(machine: Machine) -> int:
	A = np.array([[int(i in b) for b in machine.buttons] for i in range(len(machine.joltage))])
	b = np.array(machine.joltage).ravel()
	c = np.ones(A.shape[1])

	constraints = LinearConstraint(A, b, b)  # Ax = b
	bounds = Bounds(lb=0, ub=np.inf)
	integrality = np.ones(len(machine.buttons))
	result = milp(c, constraints=constraints, bounds=bounds, integrality=integrality)

	return int(round(result.fun))


def solve_part_1(input_str: str, is_example_input: bool) -> str:
	machines = parse_input(input_str)
	count = 0
	for machine in machines:
		count += fewest_button_presses_to_match_indicators(machine)
	return str(count)


def solve_part_2(input_str: str, is_example_input: bool) -> str:
	machines = parse_input(input_str)
	count = 0
	for machine in machines:
		count += fewest_button_presses_to_match_joltage(machine)
	return str(count)


if __name__ == '__main__':
	solve_parts(year, day, solve_part_1, solve_part_2)
