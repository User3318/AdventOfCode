from aoc import solve_parts

year, day = 2026, 1

def get_id_count_dict(input_str: str) -> dict[int, int]:
    id_counts : dict[int,int] = {}
    for line in input_str.splitlines():
        line = int(line)
        if line not in id_counts:
            id_counts[line] = 0
        id_counts[line] += 1
    return id_counts

def solve_part_1(input_str: str, is_example_input: bool) -> str:
    id_counts = get_id_count_dict(input_str)
    sorted_ids = sorted(id_counts.keys(), key=lambda k: id_counts[k])
    res = 1
    for id in sorted_ids[-3:]:
        res *= id
    return str(res)


def solve_part_2(input_str: str, is_example_input: bool) -> str:
    id_counts = get_id_count_dict(input_str)
    sorted_ids = sorted(id_counts.keys(), key=lambda k: id_counts[k])
    res = 1
    for id in sorted_ids[:3]:
        res *= id
    return str(res)


if __name__ == '__main__':
	solve_parts(year, day, solve_part_1, solve_part_2)
