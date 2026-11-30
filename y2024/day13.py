import io

from aoc import solve_parts


class ClawMachine:
    def __init__(self, button_a: tuple[int, int], button_b: tuple[int, int], target: tuple[int, int]):
        self.button_a = button_a
        self.button_b = button_b
        self.target = target
    def __str__(self):
        return f"A:({self.button_a}), B:({self.button_b}) => {self.target})"
    def __repr__(self):
        return str(self)

def get_minimum_tokens_required(cm: ClawMachine) -> int | None:
    a_x, a_y = cm.button_a[0], cm.button_a[1]
    b_x, b_y = cm.button_b[0], cm.button_b[1]
    t_x, t_y = cm.target[0], cm.target[1]

    y = (a_x*t_y - a_y*t_x) / (a_x*b_y - a_y*b_x)
    x = (t_x - b_x * y) / a_x
    if x < 0 or y < 0:
        return None
    if not float.is_integer(y) or not float.is_integer(x):
        return None
    return int(3*int(x)+int(y))

def minimum_tokens_required(claw_machines: list[ClawMachine]) -> int:
    token_sum = 0
    for claw_machine in claw_machines:
        token_cost = get_minimum_tokens_required(claw_machine)
        if token_cost is not None:
            token_sum += token_cost
    return token_sum

def parse_input(input_str: str, sample: bool = False) -> list[ClawMachine]:
    with io.StringIO(input_str) as f:
        lines = [l for l in f.readlines() if l != "\n"]
        out = []
        for i in range(len(lines)//3):
            a_line = lines[i*3]
            button_a = int(a_line[a_line.index("X")+1:a_line.index(",")]), int(a_line[a_line.index("Y")+1:])
            b_line = lines[i*3+1]
            button_b = int(b_line[b_line.index("X")+1:b_line.index(",")]), int(b_line[b_line.index("Y")+1:])
            t_line = lines[i*3+2]
            target = int(t_line[t_line.index("X=")+2:t_line.index(",")]), int(t_line[t_line.index("Y=")+2:])

            out.append(ClawMachine(button_a, button_b, target))
        return out


year, day = 2024, 13


def solve_part_1(input_str: str, is_example_input: bool) -> str:
    return str(minimum_tokens_required(parse_input(input_str, sample=is_example_input)))


def solve_part_2(input_str: str, is_example_input: bool) -> str:
    claw_machines = parse_input(input_str, sample=is_example_input)
    for claw_machine in claw_machines:
        claw_machine.target = (claw_machine.target[0] + 10000000000000, claw_machine.target[1] + 10000000000000)
    return str(minimum_tokens_required(claw_machines))


if __name__ == '__main__':
    solve_parts(year, day, solve_part_1, solve_part_2)
