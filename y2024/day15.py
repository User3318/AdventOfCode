import io

from aoc import solve_parts


def get_double_wide_map(warehouse_map: list[list[chr]]) -> list[list[chr]]:
    double_wide_map = []
    get_double_wide_chars = lambda c: {'#':['#','#'], '.':['.', '.'], '@':['@','.'], 'O':['[',']']}[c]
    for row in warehouse_map:
        double_wide_map.append([])
        for c in row:
            double_wide_map[-1] += get_double_wide_chars(c)
    return double_wide_map

def get_robot_position(warehouse_map: list[list[chr]]) -> tuple[int, int]:
    for y in range(len(warehouse_map)):
        for x in range(len(warehouse_map[y])):
            if warehouse_map[y][x] == '@':
                return x, y

def get_gps_box_sum(warehouse_map) -> int:
    gps_box_sum = 0
    for y in range(len(warehouse_map)):
        for x in range(len(warehouse_map[y])):
            if warehouse_map[y][x] in ('O', '['):
                gps_box_sum += 100 * y + x
    return gps_box_sum

def swap_objects(m, pos1, pos2):
    c1 = m[pos1[1]][pos1[0]]
    m[pos1[1]][pos1[0]] = m[pos2[1]][pos2[0]]
    m[pos2[1]][pos2[0]] = c1

def is_free_field(m, pos):
    return m[pos[1]][pos[0]] == '.'

def is_wall(m, pos):
    return m[pos[1]][pos[0]] == '#'

def is_pushable_box(warehouse_map: list[list[chr]], box_pos: tuple[int, int], direction: tuple[int,int]) -> bool:
    box_x, box_y = box_pos
    if warehouse_map[box_y][box_x] == 'O':
        new_box_pos = box_x + direction[0], box_y + direction[1]
        return is_free_field(warehouse_map, new_box_pos) or is_pushable_box(warehouse_map, new_box_pos, direction)

    if warehouse_map[box_y][box_x] in ('[', ']'):
        if direction[1] == 0: # vertical
            new_box_pos = box_x + direction[0]*2, box_y
            return is_free_field(warehouse_map, new_box_pos) or is_pushable_box(warehouse_map, new_box_pos, direction)
        new_box1_pos = box_x, box_y + direction[1]
        new_box2_pos = box_x + (1 if warehouse_map[box_y][box_x] == '[' else -1), box_y + direction[1]
        is_new_box1_pushable = is_free_field(warehouse_map, new_box1_pos) or is_pushable_box(warehouse_map, new_box1_pos, direction)
        is_new_box2_pushable = is_free_field(warehouse_map, new_box2_pos) or is_pushable_box(warehouse_map,new_box2_pos, direction)
        return is_new_box1_pushable and is_new_box2_pushable
    return False

def push_box(warehouse_map: list[list[chr]], box_pos: tuple[int, int], direction: tuple[int,int]) -> None:
    box_x, box_y = box_pos
    box_char = warehouse_map[box_pos[1]][box_pos[0]]
    if box_char == 'O':
        new_box_pos = box_pos[0] + direction[0], box_pos[1] + direction[1]

        push_box(warehouse_map, new_box_pos, direction)
        swap_objects(warehouse_map, box_pos, new_box_pos)
    elif box_char in ('[',']'):
        if direction[1] == 0: # vertical move
            new_box_pos1 = box_x + direction[0], box_y
            new_box_pos2 = box_x + 2*direction[0], box_y

            push_box(warehouse_map, new_box_pos2, direction)
            swap_objects(warehouse_map, new_box_pos1, new_box_pos2)
            swap_objects(warehouse_map, box_pos, new_box_pos1)
        else: # horizontal move
            box1_pos = box_pos
            box2_pos = box_pos[0] + (1 if box_char == '[' else -1), box_pos[1]
            new_box1_pos = box1_pos[0], box1_pos[1] + direction[1]
            new_box2_pos = box2_pos[0], box2_pos[1] + direction[1]

            push_box(warehouse_map, new_box1_pos, direction)
            push_box(warehouse_map, new_box2_pos, direction)
            swap_objects(warehouse_map, box1_pos, new_box1_pos)
            swap_objects(warehouse_map, box2_pos, new_box2_pos)

def simulate_robot_moves(warehouse_map: list[list[chr]], move_list: list[chr]) -> None:
    robot_pos = get_robot_position(warehouse_map)
    get_movement_dir = lambda c: {'<':(-1,0), '>':(1,0), 'v': (0,1), '^': (0,-1)}[c]
    for move in move_list:
        direction = get_movement_dir(move)
        next_robot_pos = robot_pos[0] + direction[0], robot_pos[1] + direction[1]

        if not is_wall(warehouse_map, next_robot_pos):
            if is_pushable_box(warehouse_map, next_robot_pos, direction):
                push_box(warehouse_map, next_robot_pos, direction)

            if is_free_field(warehouse_map, next_robot_pos):
                swap_objects(warehouse_map, robot_pos, next_robot_pos)
                robot_pos = next_robot_pos

def calculate_gps_box_sum_after_robot_moves(warehouse_map: list[list[chr]], move_list: list[chr]) -> int:
    simulate_robot_moves(warehouse_map, move_list)
    return get_gps_box_sum(warehouse_map)

def parse_input(input_str: str, sample: bool = False) -> tuple[list[list[chr]], list[chr]]:
    with io.StringIO(input_str) as f:
        lines = [l.replace("\n", "") for l in f.readlines()]
        map_lines = lines[:lines.index("")]
        warehouse_map = [[c for c in line] for line in map_lines]
        move_lines = lines[lines.index("")+1:]
        move_list = [move for move_line in move_lines for move in move_line]
        return warehouse_map, move_list


year, day = 2024, 15


def solve_part_1(input_str: str, is_example_input: bool) -> str:
    return str(calculate_gps_box_sum_after_robot_moves(*parse_input(input_str, sample=is_example_input)))


def solve_part_2(input_str: str, is_example_input: bool) -> str:
    parsed_map, parsed_move_list = parse_input(input_str, sample=is_example_input)
    return str(calculate_gps_box_sum_after_robot_moves(get_double_wide_map(parsed_map), parsed_move_list))


if __name__ == '__main__':
    solve_parts(year, day, solve_part_1, solve_part_2)
