import io

from aoc import solve_parts


def is_list_safe(l: list[int], problem_ignore_count = 1) -> bool:
    assert len(l) > 2
    increasing = l[0] < l[1]
    equal_or_to_steep = lambda a,b: a == b or abs(a-b) > 3
    wrong_increase_direction = lambda a,b: a < b and increasing or a > b and not increasing

    for i in range(1,len(l)):
        if equal_or_to_steep(l[i],l[i-1]) or wrong_increase_direction(l[i],l[i-1]):
            if problem_ignore_count <= 0:
                return False
            problem_ignore_count -= 1

            removed_number_list = [l[:i-1]+l[i:], l[:i] + l[i+1:]]
            # if error is due to direction, first two value could also be the problem
            if wrong_increase_direction(l[i],l[i-1]):
                removed_number_list += [l[1:], l[0:1] + l[2:]]
            return any(is_list_safe(rn_l, problem_ignore_count-1) for rn_l in removed_number_list)
    return True

def get_safe_lists(input_lists: list[list[int]]) -> list[list[int]]:
    return [l for l in input_lists if is_list_safe(l)]

def parse_input(input_str: str, sample: bool = False) -> list[list[int]]:
    with io.StringIO(input_str) as f:
        lines = f.readlines()
        return [[int(s) for s in line.split(" ")] for line in lines]


year, day = 2024, 2


def solve_part_1(input_str: str, is_example_input: bool) -> str:
    return str(len([l for l in parse_input(input_str, sample=is_example_input) if is_list_safe(l, problem_ignore_count=0)]))


def solve_part_2(input_str: str, is_example_input: bool) -> str:
    return str(len(get_safe_lists(parse_input(input_str, sample=is_example_input))))


if __name__ == '__main__':
    solve_parts(year, day, solve_part_1, solve_part_2)
