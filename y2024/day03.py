import io

from aoc import solve_parts


def try_parse_number(input_str: str, i: int) -> str:
    number_chars = "0123456789"
    for c_index in range(i,len(input_str)):
        if input_str[c_index] not in number_chars:
            return input_str[i:c_index]
    return input_str[i:]

def try_parse_mul_operation(input_str: str, i: int) -> int:
    #"mul(" + number + "," + number + ")"
    start_chars = "mul("
    divide_char = ","
    end_chars = ")"

    c_index = i + len(start_chars)
    if input_str[i:c_index] != start_chars:
        return -1

    number_a = try_parse_number(input_str, c_index)
    if len(number_a) == 0: return -1
    c_index += len(number_a)

    if input_str[c_index] != divide_char: return -1
    c_index += 1

    number_b = try_parse_number(input_str, c_index)
    if len(number_b) == 0: return -1
    c_index += len(number_b)

    if input_str[c_index] != end_chars: return -1
    return int(number_a) * int(number_b)

def try_parse_toggle_calculation(input_str: str, i: int) -> (int,bool):
    #("do()") | ("don't")
    do_calc_chars = "do()"
    dont_calc_chars = "don't()"
    if input_str[i:i + len(do_calc_chars)] == do_calc_chars:
        return i + len(do_calc_chars), True
    if input_str[i:i + len(dont_calc_chars)] == dont_calc_chars:
        return i + len(dont_calc_chars), False
    return 0, None

def parse_mul_op_result(string_to_parse: str, use_toggles: bool = True) -> int:
    #Well formed = ("mul(" + number + "," + number + ")") | ("do()") | ("don't")
    product_sum = 0
    do_calculation = True
    for i in range(len(string_to_parse)):
        steps, do_calc_parse_res = try_parse_toggle_calculation(string_to_parse, i) if use_toggles else (0, None)
        if do_calc_parse_res is not None:
            i += steps
            do_calculation = do_calc_parse_res
            continue
        if not do_calculation: continue

        mul_res = try_parse_mul_operation(string_to_parse, i)
        if mul_res != -1:
            product_sum += mul_res
    return product_sum


def parse_input(input_str: str, sample: bool = False) -> str:
    with io.StringIO(input_str) as f:
        return f.read()


year, day = 2024, 3


def solve_part_1(input_str: str, is_example_input: bool) -> str:
    return str(parse_mul_op_result(parse_input(input_str, sample=is_example_input), use_toggles=False))


def solve_part_2(input_str: str, is_example_input: bool) -> str:
    return str(parse_mul_op_result(parse_input(input_str, sample=is_example_input)))


if __name__ == '__main__':
    solve_parts(year, day, solve_part_1, solve_part_2)
