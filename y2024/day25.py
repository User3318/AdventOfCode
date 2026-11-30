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


def parse_input(sample : bool = False) -> list[list[list[str]]]:
    file_to_open = "input.txt" if not sample else "sample_input.txt"
    with open(file_to_open) as f:
        lines = [l.replace("\n", "") for l in f.readlines()]
        out = [[]]
        for line in lines:
            if line == "":
                out.append([])
            else:
                out[-1].append([c for c in line])
        return out

if __name__ == "__main__":
    parsed_input = parse_input(sample=False)
    print(parsed_input)

    unique_key_lock_pairs = get_unique_key_lock_pairs(parsed_input)
    print(unique_key_lock_pairs, 3)