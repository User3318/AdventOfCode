import math
import z3

from aoc import solve_parts
from util.vec2 import Vec2

year, day = 2026, 7

def parse_input_list(input_str: str) -> list[tuple[str, list[str|Vec2]]]:
	instructions = []
	for line in input_str.splitlines():
		splitted = line.split(' ')
		inst = [s for s in splitted[1:] if not s.islower()]
		inst = [Vec2(int(s.split(',')[0]), int(s.split(',')[1])) if ',' in s else s for s in inst]
		instructions.append((splitted[0], inst))
	return instructions

def parse_input(input_str: str) -> dict[str, list[str|Vec2]]:
	return dict(parse_input_list(input_str))

def resolve_coordinates(instructions: dict[str, list[str|Vec2]], target: str) -> Vec2|None:
	if target not in instructions:
		return None
	inst = instructions[target]

	if len(inst) == 1: # is at
		if not isinstance(inst[0], Vec2):
			raise ValueError(f"Invalid instruction for {target}: {inst[0]}")
		return inst[0]
	if len(inst) == 2 and isinstance(inst[0], str) and isinstance(inst[1], str): # is between
		inst1, isnt2 = resolve_coordinates(instructions, inst[0]), resolve_coordinates(instructions, inst[1])
		if inst1 is None or isnt2 is None:
			return None
		return (inst1 + isnt2) // 2
	if len(inst) == 2 and isinstance(inst[0], Vec2) and isinstance(inst[1], str): # is at offset
		inst1, inst2 = inst[0], resolve_coordinates(instructions, inst[1])
		if inst2 is None:
			return None
		return inst1 + inst2
	return None

def resolve_all_coordinates(instructions: dict[str, list[str|Vec2]]) -> dict[str, Vec2]:
	coordinates :  dict[str, Vec2]= {}

	worklist = [item for item in instructions.items()]
	loop_count = 0
	while len(worklist) > 0:
		location, insts = worklist.pop(0)
		unknown_count = sum(1 if (isinstance(inst, str) and inst not in coordinates) else 0 for inst in (insts + [location]))
		if unknown_count == 0: continue
		if unknown_count != 1:
			loop_count += 1
			if loop_count >= len(worklist):
				print("Endless")
				for l, i in worklist:
					unknown_count = sum(1 if (isinstance(inst, str) and inst not in coordinates) else 0 for inst in (i + [l]))
					if unknown_count <= 1:
						print(f"SOLVABLE:  {l:i}")
				break
			worklist.append((location, insts))
			continue
		loop_count = 0

		if len(insts) == 1 and isinstance(insts[0], Vec2):
			coordinates[location] = insts[0]
		elif len(insts) == 2 and isinstance(insts[0], Vec2) and isinstance(insts[1], str):
			if location not in coordinates:
				coordinates[location] = coordinates[insts[1]] + insts[0]
			else:
				coordinates[insts[1]] = coordinates[location] - insts[0]
		elif len(insts) == 2 and isinstance(insts[0], str) and isinstance(insts[1], str):
			if location not in coordinates:
				coordinates[location] = (coordinates[insts[0]] + coordinates[insts[1]])
			elif insts[0] not in coordinates:
				coordinates[insts[0]] = (coordinates[location] * 2 - coordinates[insts[1]])
			elif insts[1] not in coordinates:
				coordinates[insts[1]] = (coordinates[location] * 2 - coordinates[insts[0]])
		else:
			raise ValueError(f"Invalid instruction for {location}: {insts}")
	return coordinates

def resolve_all_coordinates_with_z3(instructions: list[tuple[str, list[str|Vec2]]]) -> dict[str, Vec2]:
	names = {location for location, _ in instructions} | {inst for _, insts in instructions for inst in insts if isinstance(inst, str)}
	xs = {name: z3.Real(f"{name}_x") for name in names}
	ys = {name: z3.Real(f"{name}_y") for name in names}

	solver = z3.Solver()
	for location, insts in instructions:
		if len(insts) == 1 and isinstance(insts[0], Vec2): # is at
			solver.add(xs[location] == insts[0].x, ys[location] == insts[0].y)
		elif len(insts) == 2 and isinstance(insts[0], Vec2) and isinstance(insts[1], str): # is at offset
			solver.add(xs[location] == xs[insts[1]] + insts[0].x, ys[location] == ys[insts[1]] + insts[0].y)
		elif len(insts) == 2 and isinstance(insts[0], str) and isinstance(insts[1], str): # is between
			solver.add(xs[location] * 2 == xs[insts[0]] + xs[insts[1]], ys[location] * 2 == ys[insts[0]] + ys[insts[1]])
		else:
			raise ValueError(f"Invalid instruction for {location}: {insts}")

	if solver.check() != z3.sat:
		raise ValueError("Could not solve coordinate system")
	model = solver.model()

	def to_int(var: z3.ArithRef) -> int:
		value = model.eval(var, model_completion=True)
		if not isinstance(value, z3.RatNumRef):
			raise ValueError(f"Non-rational value for {var}: {value}")
		return math.floor(value.as_fraction())

	return {name: Vec2(to_int(xs[name]), to_int(ys[name])) for name in names}

def solve_part_1(input_str: str, is_example_input: bool) -> str:
	instructions = parse_input(input_str)
	coordinates = resolve_coordinates(instructions, 'SHOVEL')
	if coordinates is None:
		raise ValueError("Could not resolve coordinates for SHOVEL")
	return f"{coordinates.x},{coordinates.y}"


# Tried without z3, but circular dependencies made this really hard, had to use z3 to solve the system of equations instead...
def solve_part_2(input_str: str, is_example_input: bool) -> str:
	instructions = parse_input_list(input_str) # locations can appear multiple times, so keep every instruction
	#There is an X, but not as X -> instruction, rather only as instruction parameters. ->  instructions can be read in reverse.
	coordinates = resolve_all_coordinates_with_z3(instructions)
	return f"{coordinates['X'].x},{coordinates['X'].y}"


if __name__ == '__main__':
	solve_parts(year, day, solve_part_1, solve_part_2)
