import io
from collections import defaultdict

from aoc import solve_parts


def get_total_distance(left: list, right: list) -> int:
    assert len(left) == len(right)
    left.sort()
    right.sort()

    difference = sum(abs(left[i] - right[i]) for i in range(len(left)))
    return difference

def get_similarity_score(left: list, right: list) -> int:
    assert len(left) == len(right)
    right_count_dict = defaultdict(int)
    for n in right:
        right_count_dict[n] += 1

    similarity = sum(n*right_count_dict[n] for n in left if n in right_count_dict)
    return similarity

def parse_input(input_str: str, sample: bool = False) -> tuple[list[int], list[int]]:
    left_list = []
    right_list = []
    with io.StringIO(input_str) as f:
        lines = f.readlines()
        for line in lines:
            l_split = line.split("   ")
            left_list.append(int(l_split[0]))
            right_list.append(int(l_split[1]))
    return left_list, right_list


year, day = 2024, 1


def solve_part_1(input_str: str, is_example_input: bool) -> str:
    return str(get_total_distance(*parse_input(input_str, sample=is_example_input)))


def solve_part_2(input_str: str, is_example_input: bool) -> str:
    return str(get_similarity_score(*parse_input(input_str, sample=is_example_input)))


if __name__ == '__main__':
    solve_parts(year, day, solve_part_1, solve_part_2)
