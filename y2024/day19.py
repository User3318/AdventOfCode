import io

from aoc import solve_parts


def is_design_possible(towels: list[str], design: str, design_pattern_dict: dict) -> int:
    if design in design_pattern_dict:
        return design_pattern_dict[design]

    is_possible = False
    if design == "":
        is_possible = True

    for towel in towels:
        if design.startswith(towel) and is_design_possible(towels, design[len(towel):], design_pattern_dict):
            is_possible = True
    design_pattern_dict[design] = is_possible
    return is_possible

def get_design_arrangement_count(towels: list[str], design: str, design_pattern_dict: dict) -> int:
    if design in design_pattern_dict:
        return design_pattern_dict[design]

    arrangement_count = 0
    if design == "":
        arrangement_count = 1
    for towel in towels:
        if design.startswith(towel):
            arrangement_count += get_design_arrangement_count(towels, design[len(towel):], design_pattern_dict)
    design_pattern_dict[design] = arrangement_count
    return arrangement_count

def count_possible_designs(towels: list[str], designs: list[str]) -> tuple[int,int]:
    possible_design_count = 0
    possible_design_arrangement_count = 0
    for design in designs:
        if is_design_possible(towels, design, {}):
            possible_design_count += 1
            possible_design_arrangement_count += get_design_arrangement_count(towels, design, {})
    return possible_design_count, possible_design_arrangement_count

def parse_input(input_str: str, sample: bool = False) -> tuple[list[str], list[str]]:
    with io.StringIO(input_str) as f:
        lines = [l.replace("\n", "") for l in f.readlines()]
        available_towels = [s.replace(" ","") for s in lines[0].split(",")]
        target_towel_designs = [s.replace(" ","") for s in lines[2:]]
        return available_towels, target_towel_designs


year, day = 2024, 19


def solve_part_1(input_str: str, is_example_input: bool) -> str:
    return str(count_possible_designs(*parse_input(input_str, sample=is_example_input))[0])


def solve_part_2(input_str: str, is_example_input: bool) -> str:
    return str(count_possible_designs(*parse_input(input_str, sample=is_example_input))[1])


if __name__ == '__main__':
    solve_parts(year, day, solve_part_1, solve_part_2)
