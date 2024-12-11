from collections import defaultdict
from math import log10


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


def parse_input(sample : bool = False) -> list[int]:
    file_to_open = "input.txt" if not sample else "sample_input.txt"
    with open(file_to_open) as f:
        lines = [l.replace("\n", "") for l in f.readlines()]
        only_row = lines[0]
        return [int(s) for s in only_row.split(" ")]


if __name__ == "__main__":
    parsed_input = parse_input(sample=False)

    stone_count_25 = get_simulated_stone_count_simple(parsed_input, 25)
    print("Stone count after 25 steps:", stone_count_25)

    stone_count_75 = get_fast_simulated_stone_count(parsed_input, 75)
    print("Stone count after 75 steps:", stone_count_75)
