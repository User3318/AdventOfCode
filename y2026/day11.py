from operator import add, gt, lt, sub

from aoc import solve_parts

year, day = 2026, 11

class Condition:
	def __init__(self, comperator_str, value_str):
		# acc comp value
		self.comparator = lt if comperator_str == "<" else gt
		self.value = int(value_str)

	def check(self, acc_value: int) -> bool:
		return self.comparator(acc_value, self.value)

	def check_range(self, acc_value_range: tuple[int,int]) -> tuple[tuple[int,int]|None, tuple[int,int]|None]:
		if self.comparator == gt: # acc > value
			if acc_value_range[0] > self.value: return acc_value_range, None
			elif acc_value_range[1] <= self.value: return None, acc_value_range
			else: return (self.value + 1, acc_value_range[1]), (acc_value_range[0], self.value)
		elif self.comparator == lt: # acc < value
			if acc_value_range[1] < self.value: return acc_value_range, None
			elif acc_value_range[0] >=self.value: return None, acc_value_range
			else: return (acc_value_range[0], self.value-1), (self.value, acc_value_range[1])
		raise ValueError("Unknown comparator type")

class Instruction:
	def __init__(self, instruction_str: str):
		parts = instruction_str.split(" ")
		operation, condition = parts[2:5], parts[5:]
		self.operation_value = int(operation[2]) if operation[0] == "acc" else int(operation[0])
		self.operation_type = add if operation[0] == "acc" else sub
		self.condition = None if len(condition) == 0 else Condition(condition[2], condition[3])

	def apply(self, acc_value: int) -> int:
		if self.condition is None or self.condition.check(acc_value):
			return self.operation_type(self.operation_value, acc_value)
		return acc_value

	def  reverse(self, acc_values:list[tuple[int,int]]) -> list[tuple[int,int]]:
		previous = []
		for acc_min, acc_max in acc_values:
			if self.operation_type == add:
				inverted = (acc_min - self.operation_value, acc_max - self.operation_value)
			else:
				inverted = (self.operation_value - acc_max, self.operation_value - acc_min)
			if self.condition is None:
				previous.append(inverted)
			else:
				executed, _ = self.condition.check_range(inverted)
				_, skipped = self.condition.check_range((acc_min, acc_max))
				previous += [values for values in (executed, skipped) if values is not None]

		merged = []
		for acc_min, acc_max in sorted(previous):
			if merged and acc_min <= merged[-1][1] + 1:
				merged[-1] = merged[-1][0], max(acc_max, merged[-1][1])
			else:
				merged.append((acc_min, acc_max))
		return merged

def solve_part_1(input_str: str, is_example_input: bool) -> str:
	acc_value = 2026
	for line in input_str.splitlines():
		acc_value = Instruction(line).apply(acc_value)
	return str(acc_value)


def solve_part_2(input_str: str, is_example_input: bool) -> str:
	acc_values = [(2026,2026)]
	lines = input_str.splitlines()
	for line in lines[::-1]:
		acc_values = Instruction(line).reverse(acc_values)
	location_id_count = sum(max_acc - min_acc + 1 for min_acc, max_acc in acc_values)
	return str(location_id_count)


if __name__ == '__main__':
	solve_parts(year, day, solve_part_1, solve_part_2)
