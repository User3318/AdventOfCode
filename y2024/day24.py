import io
import random

from aoc import solve_parts


def get_gate_string(gate: str, gate_dict: dict[str, tuple[str, str, str]]) -> str:
    if gate not in gate_dict:
        return "[" + gate + "]"
    i1, op, i2 = gate_dict[gate]
    g1, g2 = sorted([get_gate_string(i1, gate_dict), get_gate_string(i2, gate_dict)])
    return "(" + g1 + op + g2 + ")"

def get_gate_output(i1: bool, operation: str, i2: bool) -> bool:
    if operation == "&":
        return i1 & i2
    elif operation == "|":
        return i1 | i2
    elif operation == "^":
        return i1 ^ i2
    raise ValueError("Invalid operation")

def get_z_output_number(input_values: dict[str, bool], gate_dict: dict[str, tuple[str,str,str]]) -> int:
    def resolve_gate(output: str) -> bool:
        if output not in input_values:
            i1, op, i2 = gate_dict[output]
            input_values[output] = get_gate_output(resolve_gate(i1), op, resolve_gate(i2))
        return input_values[output]

    for gate in gate_dict:
        resolve_gate(gate)

    z_value = sum(2**int(z[1:]) for z in input_values if z[0] == 'z' and input_values[z])
    return z_value

def verify_addition_gate(gate_dict: dict[str, tuple[str,str,str]], input_bit_size: int, test_size: int) -> bool:
    for test in range(test_size):
        x_rand = random.randint(0, 2 ** input_bit_size - 1)
        y_rand = random.randint(0, 2 ** input_bit_size - 1)
        x_bin = f"{bin(x_rand)[2:].zfill(input_bit_size)}"
        y_bin = f"{bin(y_rand)[2:].zfill(input_bit_size)}"

        inputs = dict()
        index = [f"{n:0>{2}}" for n in range(input_bit_size)]
        for i in range(len(index)):
            inputs['x' + index[i]] = x_bin[len(index) - i - 1] == '1'
            inputs['y' + index[i]] = y_bin[len(index) - i - 1] == '1'

        if x_rand + y_rand != get_z_output_number(inputs, gate_dict):
            return False
    return True

def find_wrong_gates(gate_dict_to_check: dict[str, tuple[str,str,str]]) -> list[str]:
    outputs = sorted([i for i in gate_dict_to_check if i[0] == 'z'])
    inputs = sorted([i for i in gate_dict_to_check if i[0] == 'x' or i[0] == 'y'])
    input_bit_size = len(outputs) - 1

    correct_gate_dict = generate_addition_gates(input_bit_size)
    wrong_gates = []

    same_gates = lambda correct_g, check_g: get_gate_string(correct_g, correct_gate_dict) == get_gate_string(check_g, gate_dict_to_check)
    for o in outputs:
        correct_gate = o
        check_gate = o
        while not same_gates(correct_gate, check_gate):
            correct_op1, correct_op, correct_op2 = correct_gate_dict[correct_gate]
            check_op1, check_op, check_op2 = gate_dict_to_check[check_gate]
            if check_op != correct_op:
                print("Wrong Operation", check_op, "instead of", correct_op)
                gate_dict_to_check[check_gate] = (check_op1, correct_op, check_op2)
            elif not same_gates(correct_op1, check_op1):
                print("Wrong gate input1", check_op1, "instead of", correct_op1)
                for gate in gate_dict_to_check:
                    if same_gates(correct_op1, gate):
                        gate_dict_to_check[check_gate] = (gate, correct_op, check_op2)
            elif not same_gates(correct_op2, check_op2):
                print("Wrong gate input2", check_op2, "instead of", correct_op2)
                for gate in gate_dict_to_check:
                    if same_gates(correct_op2, gate):
                        gate_dict_to_check[check_gate] = (check_op1, correct_op, gate)
            else:
                print(get_gate_string(correct_gate, correct_gate_dict))
                print(get_gate_string(check_gate, gate_dict_to_check))
            input()


    return sorted(wrong_gates)

def generate_addition_gates(input_bit_size: int, verify_with_random_number_count: int = 100) -> dict[str, tuple[str,str,str]]:
    two_digit_number = lambda n: f"{n:0>{2}}"
    addition_gates = dict()
    c_out_gates = []
    for i in range(input_bit_size+1):
        tdn = two_digit_number(i)
        x_in,y_in,z_out,c_out = (s + tdn for s in "xyzc")

        if i == 0:
            addition_gates[z_out] = (x_in, "^", y_in)
            addition_gates[c_out] = (x_in, "&", y_in)
            c_out_gates.append(c_out)
        elif i < input_bit_size:
            c_in_gate = c_out_gates[i-1]
            in_xor_gate = 'x^y' + tdn
            addition_gates[in_xor_gate] = (x_in, "^", y_in)
            addition_gates[z_out] = (in_xor_gate, "^", c_in_gate)

            in_and_gate = 'x&y' + tdn
            c_out_helper_gate = '&c_help' + tdn
            addition_gates[in_and_gate] = (x_in, "&", y_in)
            addition_gates[c_out_helper_gate] = (in_xor_gate, "&", c_in_gate)
            addition_gates[c_out] = (in_and_gate, "|", c_out_helper_gate)
            c_out_gates.append(c_out)
        elif i == input_bit_size:
            c_in_gate = c_out_gates[i - 1]
            addition_gates[z_out] = addition_gates[c_in_gate]
    assert verify_addition_gate(addition_gates, input_bit_size, verify_with_random_number_count)
    return addition_gates

def parse_input(input_str: str, sample: bool = False) -> tuple[dict[str, bool], dict[str, tuple[str,str,str]]]:
    with io.StringIO(input_str) as f:
        lines = [l.replace("\n", "") for l in f.readlines()]
        input_lines = lines[:lines.index("")]
        gate_lines = lines[lines.index("")+1:]

        input_dict = {l[:l.index(": ")]:int(l[l.index(": ")+2:])==1 for l in input_lines}
        gate_dict = {}
        for l in gate_lines:
            output_gate = l[l.index(" -> ")+4:]
            input_gate1, operation, input_gate2 = l[:l.index(" -> ")].split(' ')
            operation = {"XOR":"^", "AND":"&", "OR":"|"}[operation]
            gate_dict[output_gate] = (input_gate1, operation, input_gate2)
        return input_dict, gate_dict


year, day = 2024, 24


def solve_part_1(input_str: str, is_example_input: bool) -> str:
    return str(get_z_output_number(*parse_input(input_str, sample=is_example_input)))


def solve_part_2(input_str: str, is_example_input: bool) -> str:
    return NotImplemented


if __name__ == '__main__':
    solve_parts(year, day, solve_part_1, solve_part_2)
