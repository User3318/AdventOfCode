from aoc import solve_parts

year, day = 2026, 4

def split_string(s: str, l:int, pad_end: str|None = None) -> list[str]:
	if l == 0: return [s]
	splitted = [s[i:i+l] for i in range(0, len(s), l)]
	if pad_end is not None and len(splitted[-1]) < l:
		splitted[-1] = splitted[-1].ljust(l, pad_end)
	return splitted

def find_common_character(characters: list[str]) -> str|None:
	common_character = characters[0]
	for c in characters:
		if c == common_character or c == "?": continue
		if common_character == "?":
			common_character = c
		elif c !=  common_character:
			return None
	return common_character

def find_shortest_instruction(barcode: str) -> str:
	for size in range(1,len(barcode)):
		splitted = split_string(barcode, size)
		instruction = ""
		for i in range(0, size):
			ith_characters = [s[i] for s in splitted if i < len(s)]
			common_char = find_common_character(ith_characters)
			if common_char is None:
				instruction = None
				break
			else:
				instruction += common_char
		if instruction is not None:
			return instruction
	return barcode

def solve_part_1(input_str: str, is_example_input: bool) -> str:
	res = 0
	for barcode in input_str.splitlines():
		shortest_instruction = find_shortest_instruction(barcode)
		print(f"Barcode: {barcode}, Shortest instruction: {shortest_instruction}")
		res += len(shortest_instruction)
	return str(res)

def solve_part_2(input_str: str, is_example_input: bool) -> str:
	barcode = "".join(input_str.splitlines())
	shortest_instruction = find_shortest_instruction(barcode)
	return str(len(shortest_instruction))


if __name__ == '__main__':
	solve_parts(year, day, solve_part_1, solve_part_2)
