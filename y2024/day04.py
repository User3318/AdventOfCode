import io

from aoc import solve_parts


def count_xmas_in_directions(input_str: list[list[chr]], x:int, y:int) -> int:
    if input_str[y][x] != 'X':
        return 0

    in_list_range = lambda x,y: 0 <= y < len(input_str) and 0 <= x < len(input_str[y])
    sum = 0
    for y_dir in range(-1, 2):
        for x_dir in range(-1, 2):
            if not in_list_range(x + 3*x_dir, y + 3*y_dir):
                continue

            x_pos, y_pos = x + x_dir, y + y_dir
            if input_str[y_pos][x_pos] != 'M':
                continue

            x_pos, y_pos = x_pos + x_dir, y_pos + y_dir
            if input_str[y_pos][x_pos] != 'A':
                continue

            x_pos, y_pos = x_pos + x_dir, y_pos + y_dir
            if input_str[y_pos][x_pos] != 'S':
                continue

            sum += 1
    return sum


def count_xmas(input_str: list[list[chr]]) -> int:
    sum = 0
    for y in range(len(input_str)):
        for x in range(len(input_str[y])):
            sum += count_xmas_in_directions(input_str,x,y)
    return sum


def is_cross_max(str_arr: list[list[chr]], x: int, y: int) -> bool:
    if str_arr[y][x] != 'A':
        return False

    s = "".join([str_arr[y - 1][x - 1], str_arr[y - 1][x + 1], str_arr[y + 1][x - 1], str_arr[y + 1][x + 1]])
    if s in ["MMSS", "SSMM", "MSMS", "SMSM"]:
        return True
    return False

def count_cross_mas(input_str: list[list[chr]]) -> int:
    cross_sum = 0
    for y in range(1,len(input_str)-1):
        for x in range(1,len(input_str[y])-1):
            if is_cross_max(input_str,x,y):
                cross_sum += 1
    return cross_sum


def parse_input(input_str: str, sample: bool = False) -> list[list[chr]]:
    with io.StringIO(input_str) as f:
        return [[c for c in s.replace("\n","")] for s in f.readlines()]


year, day = 2024, 4


def solve_part_1(input_str: str, is_example_input: bool) -> str:
    return str(count_xmas(parse_input(input_str, sample=is_example_input)))


def solve_part_2(input_str: str, is_example_input: bool) -> str:
    return str(count_cross_mas(parse_input(input_str, sample=is_example_input)))


if __name__ == '__main__':
    solve_parts(year, day, solve_part_1, solve_part_2)
