import io
from collections import defaultdict
from copy import deepcopy

from aoc import solve_parts


def print_map(map: list[list[chr]]):
    for row in map:
        print(''.join(row))
    print()

def get_guard_position(map: list[list[chr]]) -> tuple[int, int]:
    for y in range(len(map)):
        for x in range(len(map[y])):
            c = map[y][x]
            if map[y][x] == '.' or map[y][x] == '#' or map[y][x] == 'X':
                continue
            if map[y][x] in "<^>v":
                return x,y

def simulate_path(map_array: list[list[chr]], current_pos: tuple[int, int]):
    direction_after_turn = lambda dir_char:  {"<":"^", "^": ">", ">":"v", "v": "<"}[dir_char]
    get_direction = lambda dir_char: {"<":(-1,0), ">":(1,0), "^": (0,-1), "v": (0,1)}[dir_char]
    get_next_step = lambda dir_char: tuple(map(sum, zip(current_pos, get_direction(dir_char))))

    next_step = get_next_step(map_array[current_pos[1]][current_pos[0]])
    while 0 <= next_step[1] < len(map_array) and 0 <= next_step[0] < len(map_array[next_step[1]]):
        if map_array[next_step[1]][next_step[0]] == '#':
            map_array[current_pos[1]][current_pos[0]] = direction_after_turn(map_array[current_pos[1]][current_pos[0]])
        else:
            map_array[next_step[1]][next_step[0]] = map_array[current_pos[1]][current_pos[0]]
            map_array[current_pos[1]][current_pos[0]] = 'X'
            current_pos = next_step
        next_step = get_next_step(map_array[current_pos[1]][current_pos[0]])
    map_array[current_pos[1]][current_pos[0]] = 'X'

def is_path_endless_loop(map_size: tuple[int,int], obstacles: set[tuple[int,int]], current_pos: tuple[int, int], current_dir: tuple[int, int]) -> bool:
    visited_places = defaultdict(set)
    visited_places[current_pos].add(current_dir)
    next_step_in_direction = lambda: tuple(map(sum, zip(current_pos, current_dir)))
    next_direction_after_turn = lambda: {(1,0): (0,1), (0,1): (-1,0), (-1,0):(0,-1), (0,-1):(1,0)}[current_dir]

    next_step = next_step_in_direction()
    while 0 <= next_step[1] < map_size[1] and 0 <= next_step[0] < map_size[0]:
        if next_step in obstacles:
            current_dir = next_direction_after_turn()
        else:
            current_pos = next_step
        if current_dir in visited_places[current_pos]:
            return True
        visited_places[current_pos].add(current_dir)
        next_step = next_step_in_direction()
    return False

def find_endless_loop_obstacles(map_array: list[list[chr]], current_pos: tuple[int, int] = None) -> list[tuple[int, int]]:
    if current_pos is None:
        current_pos = get_guard_position(map_array)
    current_dir = {"<": (-1, 0), ">": (1, 0), "^": (0, -1), "v": (0, 1)}[map_array[current_pos[1]][current_pos[0]]]
    map_size = (len(map_array[0]),len(map_array))

    simulate_path_map = deepcopy(map_array)
    simulate_path(simulate_path_map, current_pos)
    possible_obstacles = {(x, y) for y in range(len(simulate_path_map)) for x in range(len(simulate_path_map[y])) if simulate_path_map[y][x] == 'X'}
    map_obstacles = {(x, y) for y in range(len(simulate_path_map)) for x in range(len(simulate_path_map[y])) if simulate_path_map[y][x] == '#'}

    endless_obstacles = []
    for c in possible_obstacles:
        if c == current_pos:
            continue

        if is_path_endless_loop(map_size, map_obstacles.union({c}), current_pos, current_dir):
            endless_obstacles.append(c)
    return endless_obstacles

def count_guard_path(map_array: list[list[chr]], current_pos: tuple[int, int] = None) -> int:
    if current_pos is None:
        current_pos = get_guard_position(map_array)

    simulate_path(map_array, current_pos)
    return sum(sum(1 if c == 'X' else 0 for c in row) for row in map_array)

def parse_input(input_str: str, sample: bool = False) -> list[list[chr]]:
    with io.StringIO(input_str) as f:
        lines = f.readlines()
        return [[*line.replace("\n","")] for line in lines]


year, day = 2024, 6


def solve_part_1(input_str: str, is_example_input: bool) -> str:
    return str(count_guard_path(parse_input(input_str, sample=is_example_input)))


def solve_part_2(input_str: str, is_example_input: bool) -> str:
    return str(len(find_endless_loop_obstacles(parse_input(input_str, sample=is_example_input))))


if __name__ == '__main__':
    solve_parts(year, day, solve_part_1, solve_part_2)
