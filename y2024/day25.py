import io

from aoc import solve_parts


def get_key_lock_tuples(key_or_locks: list[list[list[str]]]):
    is_key = lambda l: all(c=='.' for c in l[0]) and all(c=='#' for c in l[-1])
    is_lock = lambda l: all(c == '#' for c in l[0]) and all(c == '.' for c in l[-1])
    keys = set()
    locks = set()
    for key_or_lock in key_or_locks:
        values = key_or_lock[1:-1]
        sum_values = [sum(values[j][i] == "#" for j in range(len(values))) for i in range(len(values[0]))]
        if is_key(key_or_lock):
            keys.add(tuple(s for s in sum_values))
        elif is_lock(key_or_lock):
            locks.add(tuple(s for s in sum_values))
    return keys, locks

def get_unique_key_lock_pairs(key_or_locks: list[list[list[str]]]) -> int:
    key_lock_fit = lambda k,l: all(k[i]+l[i] <= 5 for i in range(len(k)))
    keys, locks = get_key_lock_tuples(key_or_locks)
    unique_pairs = set()
    for lock in locks:
        for key in keys:
            if key_lock_fit(key,lock):
                unique_pairs.add((key,lock))
    return len(unique_pairs)


def parse_input(input_str: str, sample: bool = False) -> list[list[list[str]]]:
    with io.StringIO(input_str) as f:
        lines = [l.replace("\n", "") for l in f.readlines()]
        out = [[]]
        for line in lines:
            if line == "":
                out.append([])
            else:
                out[-1].append([c for c in line])
        return out


year, day = 2024, 25


def solve_part_1(input_str: str, is_example_input: bool) -> str:
    return str(get_unique_key_lock_pairs(parse_input(input_str, sample=is_example_input)))


if __name__ == '__main__':
    solve_parts(year, day, solve_part_1)
