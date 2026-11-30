import io

from aoc import solve_parts


def eval_equation_with_concat(evaluation: list[int], operations: int, operations_encode_base = 2) -> int:
    res = evaluation[0]
    for i in range(1,len(evaluation)):
        if operations % operations_encode_base == 0:
            res *= evaluation[i]
        elif operations % operations_encode_base == 1:
            res += evaluation[i]
        else:
            res *= 10**len(str(evaluation[i]))
            res += evaluation[i]
        operations //= operations_encode_base
    return res

def get_sum_of_evaluated_results(evaluations: list[tuple[int,list[int]]], use_concat_operator = False) -> int:
    sum_of_validated_equations = 0
    ops_count = 3 if use_concat_operator else 2
    for (eval_result, numbers) in evaluations:
        max_op_code = ops_count ** (len(numbers)-1)
        if any(eval_result == eval_equation_with_concat(numbers, op_code, ops_count) for op_code in range(max_op_code)):
            sum_of_validated_equations += eval_result
    return sum_of_validated_equations

def parse_input(input_str: str, sample: bool = False) -> list[tuple[int,list[int]]]:
    with io.StringIO(input_str) as f:
        l = []
        lines = f.readlines()
        for line in lines:
            equation = int(line[:line.index(":")]), [int(s) for s in line[line.index(":")+2:].split(" ")]
            l.append(equation)
        return l


year, day = 2024, 7


def solve_part_1(input_str: str, is_example_input: bool) -> str:
    return str(get_sum_of_evaluated_results(parse_input(input_str, sample=is_example_input)))


def solve_part_2(input_str: str, is_example_input: bool) -> str:
    return str(get_sum_of_evaluated_results(parse_input(input_str, sample=is_example_input), use_concat_operator=True))


if __name__ == '__main__':
    solve_parts(year, day, solve_part_1, solve_part_2)
