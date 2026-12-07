from aoc import solve_parts
from util.vec2 import Vec2

year, day = 2024, 21

numeric_keypad = "789\n456\n123\n 0A"
numeric_keypad_dict = {c: Vec2(x, y) for y, line in enumerate(numeric_keypad.splitlines()) for x, c in enumerate(line)}
directional_keypad = " ^A\n<v>\n"
directional_keypad_dict = {c: Vec2(x, y) for y, line in enumerate(directional_keypad.splitlines()) for x, c in enumerate(line)}
default_keypad_location = "A"
forbidden_keypad = " "

def calculate_final_result(sequence_dict: dict[str, str|int]) -> int:
	sum = 0
	for key, value in sequence_dict.items():
		sequence_length = len(value) if isinstance(value, str) else value
		numeric_part = int(''.join(filter(str.isdigit, key)))
		sum += sequence_length * numeric_part
	return sum

def get_key_pos(key: str, keypad: str) -> Vec2:
	if keypad == numeric_keypad:
		return numeric_keypad_dict[key]
	elif keypad == directional_keypad:
		return directional_keypad_dict[key]
	raise ValueError(f"Invalid keypad: {keypad}")

press_key_dict = {}
def press_key_sequence(start_key: str, target_key:str, keypad:str) -> set[str]:
	if (start_key, target_key, keypad) in press_key_dict:
		return press_key_dict[(start_key, target_key, keypad)]
	from_pos, to_pos, forbidden_pos = get_key_pos(start_key, keypad), get_key_pos(target_key, keypad), get_key_pos(forbidden_keypad, keypad)
	if from_pos == forbidden_pos or to_pos == forbidden_pos:
		raise ValueError(f"Invalid key positions: {start_key} or {target_key} is forbidden")

	pos_diff = to_pos - from_pos
	x_dir = '' if pos_diff.x == 0 else ('>' if pos_diff.x > 0 else '<')
	y_dir = '' if pos_diff.y == 0 else ('v' if pos_diff.y > 0 else '^')
	x_diff, y_diff = abs(pos_diff.x), abs(pos_diff.y)
	sequences = set()
	if from_pos + Vec2(pos_diff.x, 0) != forbidden_pos:
		sequences.add(x_dir * x_diff + y_dir * y_diff + 'A')
	if from_pos + Vec2(0, pos_diff.y) != forbidden_pos:
		sequences.add(y_dir * y_diff + x_dir * x_diff + 'A')
	press_key_dict[(start_key, target_key, keypad)] = sequences
	return sequences

class Sequence:
	def __init__(self, sequence_str: str, parent_sequence: 'Sequence|None' = None):
		self.sequence_str = sequence_str
		self.parent_sequence = parent_sequence
		self.expanded_sequence : list[set[Sequence]]= []

	def expand(self, depth: int, keypad: str = numeric_keypad, memo: dict | None = None):
		if memo is None:
			memo = {}
		if (self.sequence_str, depth, keypad) in memo:
			self.expanded_sequence = memo[(self.sequence_str, depth, keypad)]
			return
		memo[(self.sequence_str, depth, keypad)] = self.expanded_sequence
		self.expanded_sequence.clear()
		current_position = default_keypad_location
		for c in self.sequence_str:
			possible_sequence_str = press_key_sequence(current_position, c, keypad)
			current_position = c
			possible_sequences = {Sequence(seq, self) for seq in possible_sequence_str}
			if depth > 1:
				for seq in possible_sequences:
					seq.expand(depth - 1, directional_keypad, memo=memo)
			self.expanded_sequence.append(possible_sequences)

	def collapse(self) -> str:
		if len(self.expanded_sequence) == 0:
			return self.sequence_str

		sequence = ""
		for expanded_sequence_set in self.expanded_sequence:
			collapsed_sequences = [s.collapse() for s in expanded_sequence_set]
			shortest_sequence = min(collapsed_sequences, key=lambda s: len(s))
			sequence += shortest_sequence
		return sequence

	def find_minimal_collapsed_length(self, depth: int = 0, memo: dict | None = None) -> int:
		if memo is None:
			memo = {}
		if (self.sequence_str, depth) in memo:
			return memo[(self.sequence_str, depth)]
		if len(self.expanded_sequence) == 0:
			memo[(self.sequence_str, depth)] = len(self.sequence_str)
			return len(self.sequence_str)

		total_length = 0
		for expanded_sequence_set in self.expanded_sequence:
			collapsed_sequences = [s.find_minimal_collapsed_length(depth=depth+1, memo=memo) for s in expanded_sequence_set]
			total_length += min(collapsed_sequences)
		memo[(self.sequence_str, depth)] = total_length
		return total_length

	def __str__(self) -> str:
		return self.__repr__()

	def __repr__(self) -> str:
		return self.sequence_str if len(self.expanded_sequence) == 0 else f"{self.expanded_sequence})"

def solve_part_1(input_str: str, is_example_input: bool) -> str:
	res_dict = {}
	for seq in input_str.splitlines():
		sequence = Sequence(seq)
		sequence.expand(2+1)
		res_dict[seq] = sequence.collapse()
	return str(calculate_final_result(res_dict))


def solve_part_2(input_str: str, is_example_input: bool) -> str:
	res_dict = {}
	for seq in input_str.splitlines():
		sequence = Sequence(seq)
		sequence.expand(25+1)
		res_dict[seq] = sequence.find_minimal_collapsed_length()
	return str(calculate_final_result(res_dict))


if __name__ == '__main__':
    solve_parts(year, day, solve_part_1, solve_part_2)
