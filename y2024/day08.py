import io
from collections import defaultdict

from aoc import solve_parts


def get_antenna_dict(input_arr: list[list[chr]]) -> dict:
    d = defaultdict(set)
    for y in range(len(input_arr)):
        for x in range(len(input_arr[y])):
            if input_arr[y][x] != '.':
                d[input_arr[y][x]].add((x, y))
    return d

def get_valid_anti_node_positions(antennaA: tuple[int,int], antennaB: tuple[int,int], width: int, height: int) -> set[tuple[int,int]]:
    in_range = lambda pos: 0 <= pos[0] < width and 0 <= pos[1] < height
    valid_positions = set()
    distance = antennaA[0] - antennaB[0], antennaA[1] - antennaB[1]
    pos1 = antennaA[0] + distance[0], antennaA[1] + distance[1]
    if in_range(pos1):
        valid_positions.add(pos1)
    pos2 = antennaB[0] - distance[0], antennaB[1] - distance[1]
    if in_range(pos2):
        valid_positions.add(pos2)
    return valid_positions

def get_valid_harmonic_anti_node_positions(antennaA: tuple[int,int], antennaB: tuple[int,int], width: int, height: int) -> set[tuple[int,int]]:
    in_range = lambda pos: 0 <= pos[0] < width and 0 <= pos[1] < height
    valid_positions = set()
    distance = antennaA[0] - antennaB[0], antennaA[1] - antennaB[1]

    pos = antennaA
    while in_range(pos):
        valid_positions.add(pos)
        pos = pos[0] + distance[0], pos[1] + distance[1]
    pos = antennaA
    while in_range(pos):
        valid_positions.add(pos)
        pos = pos[0] - distance[0], pos[1] - distance[1]
    pos = antennaB
    while in_range(pos):
        valid_positions.add(pos)
        pos = pos[0] + distance[0], pos[1] + distance[1]
    pos = antennaB
    while in_range(pos):
        valid_positions.add(pos)
        pos = pos[0] - distance[0], pos[1] - distance[1]
    return valid_positions

def count_unique_anti_nodes(input_arr: list[list[chr]], with_resonance_harmonics = False) -> int:
    width, height = len(input_arr[0]), len(input_arr)
    antenna_dict = get_antenna_dict(input_arr)

    valid_anti_nodes = set()
    for frequency in antenna_dict:
        antennas = antenna_dict[frequency].copy()
        while len(antennas) > 0:
            antennaA = antennas.pop()
            for antennaB in antennas:
                if with_resonance_harmonics:
                    valid_antenna_anti_nodes = get_valid_harmonic_anti_node_positions(antennaA, antennaB, width, height)
                    valid_anti_nodes.update(valid_antenna_anti_nodes)
                else:
                    valid_antenna_anti_nodes = get_valid_anti_node_positions(antennaA, antennaB, width, height)
                    valid_anti_nodes.update(valid_antenna_anti_nodes)
    return len(valid_anti_nodes)


def parse_input(input_str: str, sample: bool = False) -> list[list[chr]]:
    with io.StringIO(input_str) as f:
        lines = [l.replace("\n", "") for l in f.readlines()]
        return [[c for c in s] for s in lines]


year, day = 2024, 8


def solve_part_1(input_str: str, is_example_input: bool) -> str:
    return str(count_unique_anti_nodes(parse_input(input_str, sample=is_example_input)))


def solve_part_2(input_str: str, is_example_input: bool) -> str:
    return str(count_unique_anti_nodes(parse_input(input_str, sample=is_example_input), with_resonance_harmonics=True))


if __name__ == '__main__':
    solve_parts(year, day, solve_part_1, solve_part_2)
