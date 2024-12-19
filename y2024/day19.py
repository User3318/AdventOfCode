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

def parse_input(sample : bool = False) -> tuple[list[str], list[str]]:
    file_to_open = "input.txt" if not sample else "sample_input.txt"
    with open(file_to_open) as f:
        lines = [l.replace("\n", "") for l in f.readlines()]
        available_towels = [s.replace(" ","") for s in lines[0].split(",")]
        target_towel_designs = [s.replace(" ","") for s in lines[2:]]
        return available_towels, target_towel_designs

if __name__ == "__main__":
    parsed_available_towels, parsed_target_towel_designs = parse_input(sample=False)

    possible_designs, possible_designs_arrangements = count_possible_designs(parsed_available_towels, parsed_target_towel_designs)
    print("Amount of possible designs:", possible_designs)
    print("Amount of possible design arrangements ", possible_designs_arrangements)
