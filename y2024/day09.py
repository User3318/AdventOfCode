import io

from aoc import solve_parts


def calculate_checksum(disk_map: list[int]):
    checksum = 0
    for i in range(len(disk_map)):
        if disk_map[i] != -1:
            checksum += i * disk_map[i]
    return checksum

def get_expanded_disk_map(compressed_disk_map: list[int]) -> list[int]:
    expanded_disk_map: list[int] = []
    file_id = 0
    encodes_file = True
    for i in compressed_disk_map:
        if encodes_file:
            expanded_disk_map += [file_id] * i
            file_id += 1
            encodes_file = False
        else:
            expanded_disk_map += [-1] * i
            encodes_file = True
    return expanded_disk_map

def get_free_segment_map(expanded_disk_map: list[int]) -> list[int]:
    segment_map: list[int] = []
    segment_size: int = -1
    segment: int = -1
    for i in range(len(expanded_disk_map)):
        if segment != expanded_disk_map[i]:
            segment = expanded_disk_map[i]
            segment_size = 0
        segment_size += 1
        segment_map.append(segment_size)
    return segment_map

def get_compacted_segmented_disk_map(expanded_disk_map: list[int]) -> list[int]:
    compact_disk_map: list[int] = expanded_disk_map.copy()
    source_idx = len(compact_disk_map) - 1
    destination_idx = 0
    while destination_idx <= source_idx:
        if compact_disk_map[destination_idx] != -1:
            destination_idx += 1
            continue

        file_to_move = compact_disk_map[source_idx]
        if file_to_move != -1:
            compact_disk_map[destination_idx] = file_to_move
            destination_idx += 1
        source_idx -= 1
    return compact_disk_map[:destination_idx] + [-1] * (len(compact_disk_map) - destination_idx)


def get_compacted_disk_map(expanded_disk_map: list[int]) -> list[int]:
    compact_disk_map: list[int] = expanded_disk_map.copy()
    segment_map = get_free_segment_map(compact_disk_map)

    # find leftmost space that is free and fits the required size
    def find_leftmost_free_space(size: int, max_right: int) -> int:
        for i in range(max_right):
            if compact_disk_map[i] != -1:
                continue
            if segment_map[i] == size:
                return i - size + 1
        return -1
    # if copied to free space that is larger than the file, update segment map
    def split_destination_segment_if_not_filled(destination_start_idx: int, destination_size: int):
        new_destination_segment_idx = destination_start_idx + destination_size
        new_free_size = 1
        while new_destination_segment_idx < len(segment_map) and segment_map[
            new_destination_segment_idx] == destination_size + new_free_size:
            segment_map[new_destination_segment_idx] = new_free_size
            new_destination_segment_idx += 1
            new_free_size += 1

    source_idx = len(compact_disk_map) - 1
    while source_idx >= 0:
        if compact_disk_map[source_idx] != -1:
            segment_size = segment_map[source_idx]
            destination_start_idx = find_leftmost_free_space(segment_size, source_idx)
            if destination_start_idx >= 0:
                for segment_idx in range(segment_size):
                    compact_disk_map[destination_start_idx + segment_idx] = compact_disk_map[source_idx - segment_idx]
                    compact_disk_map[source_idx - segment_idx] = -1
                split_destination_segment_if_not_filled(destination_start_idx, segment_size)
        source_idx -= segment_map[source_idx]
    return compact_disk_map


def calculate_checksum_of_compacted_disk_map(disk_map: list[int], segmented = True) -> int:
    expanded_disk_map = get_expanded_disk_map(disk_map)
    if segmented:
        compacted_segmented_disk_map = get_compacted_segmented_disk_map(expanded_disk_map)
        return calculate_checksum(compacted_segmented_disk_map)
    else:
        compacted_disk_map = get_compacted_disk_map(expanded_disk_map)
        return calculate_checksum(compacted_disk_map)


def parse_input(input_str: str, sample: bool = False) -> list[int]:
    with io.StringIO(input_str) as f:
        lines = [l.replace("\n", "") for l in f.readlines()]
        return [int(c) for s in lines  for c in s]


year, day = 2024, 9


def solve_part_1(input_str: str, is_example_input: bool) -> str:
    return str(calculate_checksum_of_compacted_disk_map(parse_input(input_str, sample=is_example_input)))


def solve_part_2(input_str: str, is_example_input: bool) -> str:
    return str(calculate_checksum_of_compacted_disk_map(parse_input(input_str, sample=is_example_input), segmented=False))


if __name__ == '__main__':
    solve_parts(year, day, solve_part_1, solve_part_2)
