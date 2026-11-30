import io

from aoc import solve_parts


def get_next_neighbors(topographic_map : list[list[int]], start_pos: tuple[int,int]) -> set[tuple[int,int]]:
    next_height_to_climb = topographic_map[start_pos[1]][start_pos[0]] + 1
    neighbors = set()

    if start_pos[0] - 1 >= 0 and topographic_map[start_pos[1]][start_pos[0] - 1] == next_height_to_climb:
        neighbors.add((start_pos[0] - 1, start_pos[1]))
    if start_pos[0] + 1 < len(topographic_map[0]) and topographic_map[start_pos[1]][start_pos[0] + 1] == next_height_to_climb:
        neighbors.add((start_pos[0] + 1, start_pos[1]))
    if start_pos[1] - 1 >= 0 and topographic_map[start_pos[1] - 1][start_pos[0]] == next_height_to_climb:
        neighbors.add((start_pos[0], start_pos[1] - 1))
    if start_pos[1] + 1 < len(topographic_map) and topographic_map[start_pos[1] + 1][start_pos[0]] == next_height_to_climb:
        neighbors.add((start_pos[0], start_pos[1] + 1))
    return neighbors


def get_reachable_peaks(topographic_map : list[list[int]], start_pos: tuple[int,int]) -> set[tuple[int,int]]:
    reachable_peaks = set()
    trail_list = {start_pos}
    while len(trail_list) > 0:
        pos = trail_list.pop()
        if topographic_map[pos[1]][pos[0]] == 9:
            reachable_peaks.add(pos)
            continue

        neighbors = get_next_neighbors(topographic_map, pos)
        trail_list.update(neighbors)
    return reachable_peaks

def sum_reachable_peaks(topographic_map : list[list[int]]) -> int:
    result = 0
    for y in range(len(topographic_map)):
        for x in range(len(topographic_map[y])):
            if topographic_map[y][x] == 0:
                result += len(get_reachable_peaks(topographic_map, (x,y)))
    return result

def get_hike_trails_to_peak(topographic_map : list[list[int]], start_pos: tuple[int,int]) -> set[tuple[int,int]]:
    trails_to_peak = set()
    trail_list = {(start_pos,)}
    while len(trail_list) > 0:
        current_trail = trail_list.pop()
        pos = current_trail[-1]
        if topographic_map[pos[1]][pos[0]] == 9:
            trails_to_peak.add(current_trail)
            continue

        neighbors = get_next_neighbors(topographic_map, pos)
        new_trails = {current_trail + (n,) for n in neighbors}
        trail_list.update(new_trails)
    return trails_to_peak

def sum_distinct_trails_to_peak(topographic_map : list[list[int]]) -> int:
    result = 0
    for y in range(len(topographic_map)):
        for x in range(len(topographic_map[y])):
            if topographic_map[y][x] == 0:
                result += len(get_hike_trails_to_peak(topographic_map, (x,y)))
    return result


def parse_input(input_str: str, sample: bool = False) -> list[list[int]]:
    with io.StringIO(input_str) as f:
        lines = [l.replace("\n", "") for l in f.readlines()]
        return [[int(c) for c in s ] for s in lines]


year, day = 2024, 10


def solve_part_1(input_str: str, is_example_input: bool) -> str:
    return str(sum_reachable_peaks(parse_input(input_str, sample=is_example_input)))


def solve_part_2(input_str: str, is_example_input: bool) -> str:
    return str(sum_distinct_trails_to_peak(parse_input(input_str, sample=is_example_input)))


if __name__ == '__main__':
    solve_parts(year, day, solve_part_1, solve_part_2)
