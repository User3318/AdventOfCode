class ChronospatialComputer:
    def __init__(self, reg_a: int, reg_b: int, reg_c: int):
        self.pc = 0
        self.reg_a = reg_a
        self.reg_b = reg_b
        self.reg_c = reg_c
        self.out = ""

    def get_combo_operand_value(self, combo_operand: int):
        assert 0 <= combo_operand < 7
        combo_value = [0, 1, 2, 3, self.reg_a, self.reg_b, self.reg_c]
        return combo_value[combo_operand]

    def do_opcode(self, opcode : int, operand: int):
        if opcode == 0:
            self.reg_a = int(self.reg_a / 2**self.get_combo_operand_value(operand))
        elif opcode == 1:
            self.reg_b ^= operand
        elif opcode == 2:
            self.reg_b = self.get_combo_operand_value(operand) % 8
        elif opcode == 3:
            if self.reg_a != 0:
                if self.pc != operand:
                    self.pc = operand
                    return
        elif opcode == 4:
            self.reg_b ^= self.reg_c
        elif opcode == 5:
            if len(self.out) > 0: self.out += ","
            self.out += str(self.get_combo_operand_value(operand) % 8)
        elif opcode == 6:
            self.reg_b = int(self.reg_a / 2**self.get_combo_operand_value(operand))
        elif opcode == 7:
            self.reg_c = int(self.reg_a / 2**self.get_combo_operand_value(operand))
        else:
            print("Invalid opcode")
        self.pc += 2

    def run_program(self, op_codes : list[int]) -> bool:
        self.pc = 0
        while self.pc < len(op_codes):
            opcode = op_codes[self.pc]
            operand = op_codes[self.pc + 1]
            self.do_opcode(opcode, operand)
        return True

def find_min_a_that_reproduces_input_op_code(op_codes: list[int]) -> int | None:
    '''while a != 0 { # Input Code needs to be analysed
    b = a % 8
    b = b ^ 5
    c = a >> b
    b = b ^ c ^ 6
    a = a >> 3
    out.add(b % 8)
    }'''
    #out = ((a % 8 ^ 5) ^ (a >> (a % 8 ^ 5)) ^ 6) % 8
    # a = a >> 3
    # output only depends on register a

    #This solution only works for op-codes with the given property:
    #The program can only have on loop and the output per loop needs to be only dependent on the value of register a at the beginning of the loop
    def __find_min_a_that_reproduces_input_op_code_recursively(op_code: list[int], size_of_subarray, a_of_subarray) -> int | None:
        for a in range(2**3):
            computer = ChronospatialComputer(a_of_subarray * 8 + a, 0, 0)
            computer.run_program(parsed_op_code)
            expected_output = ",".join(str(n) for n in op_code[len(op_code) - size_of_subarray:])
            if computer.out == expected_output:
                a_of_new_subarray = a_of_subarray * 8 + a
                if size_of_subarray == len(op_code):
                    return a_of_new_subarray
                return __find_min_a_that_reproduces_input_op_code_recursively(op_code, size_of_subarray + 1, a_of_new_subarray)
        assert True, "Unable to find matching new a"

    return __find_min_a_that_reproduces_input_op_code_recursively(op_codes, 1, 0)


def parse_input(sample : bool = False) -> tuple[list[int], list[int]]:
    file_to_open = "input.txt" if not sample else "sample_input.txt"
    with open(file_to_open) as f:
        lines = [l.replace("\n", "") for l in f.readlines()]
        register_lines = [l for l in lines if l.startswith("Register")]
        registers = [int(l[l.index(": ")+1:]) for l in register_lines]
        program_line = next(l for l in lines if l.startswith("Program"))
        op_codes = [int(op_code) for op_code in program_line[program_line.index(": ")+1:].split(",") ]
        return registers, op_codes

if __name__ == "__main__":
    parsed_register, parsed_op_code = parse_input(sample=False)

    computer = ChronospatialComputer(*parsed_register)
    computer.run_program(parsed_op_code)
    print(f"Computer Output for Register A={parsed_register[0]}: \"{computer.out}\"")

    lowest_reg_a_value_that_reproduces_op_code = find_min_a_that_reproduces_input_op_code(parsed_op_code)

    computer = ChronospatialComputer(lowest_reg_a_value_that_reproduces_op_code, parsed_register[1], parsed_register[2])
    computer.run_program(parsed_op_code)
    assert computer.out == ",".join([str(i) for i in parsed_op_code])
    print("Lowest value for Register A to reproduce op-code:", lowest_reg_a_value_that_reproduces_op_code)