import random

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
    def get_gate_string(gate: str, gate_dict: dict[str, tuple[str,str,str]]) -> str:
        if gate not in gate_dict:
            return "["+gate+"]"
        i1, op, i2 = gate_dict[gate]
        g1, g2 = sorted([get_gate_string(i1, gate_dict), get_gate_string(i2, gate_dict)])
        return "("+g1+op+g2+")"

    outputs = sorted([i for i in gate_dict_to_check if i[0] == 'z'])
    input_bit_size = len(outputs) - 1

    correct_gates = generate_addition_gates(input_bit_size)
    wrong_gates = set()
    #TODO compare and find wrong gates
    return []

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

def parse_input(sample : bool = False) -> tuple[dict[str, bool], dict[str, tuple[str,str,str]]]:
    file_to_open = "input.txt" if not sample else "sample_input.txt"
    with open(file_to_open) as f:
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

if __name__ == "__main__":
    parsed_input_dict, parsed_gate_dict = parse_input(sample=False)

    z_number = get_z_output_number(parsed_input_dict, parsed_gate_dict)
    print(z_number, 2024)

    get_gates_to_swap = find_wrong_gates(parsed_gate_dict)
    print(",".join(sorted(get_gates_to_swap)))


