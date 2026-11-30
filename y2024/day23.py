import io
from collections import defaultdict

from aoc import solve_parts


def get_connection_dict(connections: list[tuple[str,str]]) -> defaultdict[str,set[str]]:
    connection_dict = defaultdict(set)
    for connection in connections:
        connection_dict[connection[0]].add(connection[1])
        connection_dict[connection[1]].add(connection[0])
    return connection_dict

def count_chief_historian_computer_groups(connections: list[tuple[str,str]]) -> int:
    connection_dict = get_connection_dict(connections)
    groups = set()
    for computer in connection_dict:
        if not computer.startswith('t'):
            continue

        for connected_computer in connection_dict[computer]:
            group = connection_dict[computer].intersection(connection_dict[connected_computer])
            for third_computer in group:
                connection_group = tuple(sorted([computer, connected_computer, third_computer]))
                groups.add(connection_group)
    return len(groups)

def find_largest_computer_group(connections: list[tuple[str,str]]) -> tuple[str]:
    connection_dict = get_connection_dict(connections)
    prev_connection_groups = set()
    connection_groups = {(computer,) for computer in connection_dict}
    while len(connection_groups)>0:
        new_connection_group = set()
        for connection_group in connection_groups:
            for computer in connection_dict:
                if computer not in connection_group and connection_dict[computer].issuperset(connection_group):
                    new_group = tuple(sorted(list(connection_group) + [computer]))
                    new_connection_group.add(new_group)
        prev_connection_groups = connection_groups
        connection_groups = new_connection_group
    return next(g for g in prev_connection_groups)

def parse_input(input_str: str, sample: bool = False) -> list[tuple[str,str]]:
    with io.StringIO(input_str) as f:
        lines = [l.replace("\n", "") for l in f.readlines()]
        return [(line[0:2], line[3:5]) for line in lines]


year, day = 2024, 23


def solve_part_1(input_str: str, is_example_input: bool) -> str:
    return str(count_chief_historian_computer_groups(parse_input(input_str, sample=is_example_input)))


def solve_part_2(input_str: str, is_example_input: bool) -> str:
    return ",".join(find_largest_computer_group(parse_input(input_str, sample=is_example_input)))


if __name__ == '__main__':
    solve_parts(year, day, solve_part_1, solve_part_2)
