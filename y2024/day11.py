import io
from collections import defaultdict
from math import log10

from aoc import solve_parts


def simulate_stone_step(stone: int) -> list[int]:
    if stone == 0:
        return [1]

    digits = int(log10(stone)) + 1
    if digits % 2 == 0:
        split_base = 10 ** (digits // 2)
        return [stone // split_base, stone % split_base]
    else:
        return [stone * 2024]

def get_fast_simulated_stone_count(stones: list[int], step_count: int) -> int:
    stone_set = {stone for stone in stones}
    stone_count = {stone:1 for stone in stones}
    for i in range(step_count):
        simulated_stone_set = set()
        simulated_stone_count = defaultdict(int)

        for stone in stone_set:
            simulated_stones = simulate_stone_step(stone)
            for sim_stone in simulated_stones:
                simulated_stone_count[sim_stone] += stone_count[stone]
            simulated_stone_set.update(simulated_stones)

        stone_set = simulated_stone_set
        stone_count = simulated_stone_count
    return sum(v for v in stone_count.values())


def get_simulated_stone_count_simple(stones: list[int], step_count: int) -> int:
    for i in range(step_count):
        simulated_stones = []
        for stone in stones:
            simulated_stones += simulate_stone_step(stone)
        stones = simulated_stones
    return len(stones)


def parse_input(input_str: str, sample: bool = False) -> list[int]:
    with io.StringIO(input_str) as f:
        lines = [l.replace("\n", "") for l in f.readlines()]
        only_row = lines[0]
        return [int(s) for s in only_row.split(" ")]


year, day = 2024, 11


def solve_part_1(input_str: str, is_example_input: bool) -> str:
    return str(get_simulated_stone_count_simple(parse_input(input_str, sample=is_example_input), 25))


def solve_part_2(input_str: str, is_example_input: bool) -> str:
    return str(get_fast_simulated_stone_count(parse_input(input_str, sample=is_example_input), 75))


if __name__ == '__main__':
    solve_parts(year, day, solve_part_1, solve_part_2)
