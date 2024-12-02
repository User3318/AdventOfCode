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

def parse_input(sample : bool = False) -> list[list[int]]:
    file_to_open = "input.txt" if not sample else "sample_input.txt"
    with open(file_to_open) as f:
        lines = f.readlines()
        return [[int(s) for s in line.split(" ")] for line in lines]

if __name__ == "__main__":
    input_list = parse_input()

    safe_lists = get_safe_lists(input_list)
    print(f"Amount of safe lists: {len(safe_lists)}")