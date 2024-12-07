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

def parse_input(sample : bool = False) -> list[tuple[int,list[int]]]:
    file_to_open = "input.txt" if not sample else "sample_input.txt"
    with open(file_to_open) as f:
        l = []
        lines = f.readlines()
        for line in lines:
            equation = int(line[:line.index(":")]), [int(s) for s in line[line.index(":")+2:].split(" ")]
            l.append(equation)
        return l


if __name__ == "__main__":
    parsed_input = parse_input(sample=False)
    non_concat_res = get_sum_of_evaluated_results(parsed_input)
    print("Result for +,*:",non_concat_res,"(SAMPLE:3749)")
    concat_res = get_sum_of_evaluated_results(parsed_input, use_concat_operator=True)
    print("Result for +,*,||:", concat_res, "(SAMPLE:11387)")
