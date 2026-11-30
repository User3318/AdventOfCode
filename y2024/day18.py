import io
import heapq

from aoc import solve_parts


def simulate_bytes_falling(memory_map: list[list[chr]], bytes_falling: list[tuple[int, int]]) -> None:
    for byte in bytes_falling:
        memory_map[byte[1]][byte[0]] = '#'

def get_position_neighbors(map_size: tuple[int,int], pos: tuple[int, int], with_diagonal_neighbors = False) -> set[tuple[int, int]]:
    neighbors: set[tuple[int, int]] = {(pos[0], pos[1] - 1), (pos[0], pos[1] + 1), (pos[0] - 1, pos[1]), (pos[0] + 1, pos[1])}
    if with_diagonal_neighbors:
        neighbors.update({(pos[0] - 1, pos[1] - 1), (pos[0] - 1, pos[1] + 1), (pos[0] +1, pos[1] - 1), (pos[0] + 1, pos[1] + 1)})

    filtered_neighbors = {n for n in neighbors if -1 < n[0] < map_size[0] and -1 < n[1] < map_size[1]}
    return filtered_neighbors

def get_min_path_to_exit(memory_map: list[list[chr]], start: tuple[int, int], end: tuple[int, int]) -> int:
    map_size = len(memory_map[0]), len(memory_map)
    open_positions = [(0, start)]
    closed_positions = {}
    while len(open_positions) > 0:
        value, position = heapq.heappop(open_positions)
        if position in closed_positions:
            continue

        closed_positions[position] = value
        for neighbor in get_position_neighbors(map_size, position):
            if memory_map[neighbor[1]][neighbor[0]] == '#':
                continue
            if neighbor == end:
                return value+1
            heapq.heappush(open_positions, (value+1, neighbor))
    return -1

def get_min_steps_to_reach_exit(memory_map: list[list[chr]], bytes_falling: list[tuple[int, int]], falling_byte_count) -> int:
    simulate_bytes_falling(memory_map, bytes_falling[:falling_byte_count])

    start = (0,0)
    end = (len(memory_map)-1, len(memory_map[len(memory_map)-1])-1)
    min_path = get_min_path_to_exit(memory_map, start, end)
    return min_path

def get_first_blocking_byte(memory_map: list[list[chr]], bytes_falling: list[tuple[int, int]]):
    map_size = len(memory_map[0]), len(memory_map)
    north, east, south, west = (0,-1), (map_size[0], 0), (0, map_size[1]), (-1, 0)
    byte_group_dict = {north: {north}, east: {east}, south: {south}, west: {west}}
    for byte in bytes_falling:
        connected_groups = [{byte}]
        #add side group if on one side of map
        if byte[0] == 0: connected_groups.append(byte_group_dict[west])
        if byte[0] == map_size[0] - 1: connected_groups.append(byte_group_dict[east])
        if byte[1] == 0: connected_groups.append(byte_group_dict[north])
        if byte[1] == map_size[1] - 1: connected_groups.append(byte_group_dict[south])

        # get neighbor groups
        for neighbor in get_position_neighbors(map_size, byte, with_diagonal_neighbors=True):
            if neighbor in byte_group_dict:
                connected_groups.append(byte_group_dict[neighbor])

        # merge groups
        connected_walls = set()
        for connected_group in connected_groups:
            connected_walls.update(connected_group)

        if (north in connected_walls and south in connected_walls) or (east in connected_walls and west in connected_walls):
            return byte

        # update position groups
        for position in connected_walls:
            byte_group_dict[position] = connected_walls
    return None

#simple brute force approach works as well
def get_first_blocking_byte_bruteforce(memory_map: list[list[chr]], bytes_falling: list[tuple[int, int]]):
    for i in range(len(bytes_falling)):
        if get_min_steps_to_reach_exit(memory_map, bytes_falling, i) == -1:
            return bytes_falling[i-1]
    return None

def parse_input(input_str: str, sample: bool = False) -> tuple[list[tuple[int, int]], list[list[chr]], int]:
    exit_position = (6,6) if sample else (70,70)
    falling_byte_count = 12 if sample else 1024

    with io.StringIO(input_str) as f:
        lines = [l.replace("\n", "") for l in f.readlines()]

        positions = [(int(l[:l.index(",")]), int(l[l.index(",")+1:])) for l in lines]
        byte_map = [['.' for _ in range(exit_position[0] + 1)] for _ in range(exit_position[1] + 1)]
        return positions, byte_map, falling_byte_count


year, day = 2024, 18


def solve_part_1(input_str: str, is_example_input: bool) -> str:
    parsed_bytes, parsed_map, parsed_falling_byte_count = parse_input(input_str, sample=is_example_input)
    return str(get_min_steps_to_reach_exit(parsed_map, parsed_bytes, parsed_falling_byte_count))


def solve_part_2(input_str: str, is_example_input: bool) -> str:
    parsed_bytes, parsed_map, _ = parse_input(input_str, sample=is_example_input)
    x, y = get_first_blocking_byte(parsed_map, parsed_bytes)
    return f"{x},{y}"


if __name__ == '__main__':
    solve_parts(year, day, solve_part_1, solve_part_2)
