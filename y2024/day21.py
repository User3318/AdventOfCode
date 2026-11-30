import io
import itertools

from aoc import solve_parts


numeric_keypad = [['7', '8', '9'],
                  ['4', '5', '6'],
                  ['1', '2', '3'],
                  [' ', '0', 'A']]
numeric_keypad_dict = dict()

directional_keypad = [[' ', '^', 'A'],
                      ['<', 'v', '>']]
directional_keypad_dict = dict()


def move_to_button_sequence(from_button: chr, to_button: chr, keypad: list[list[chr]]) -> list[chr]:
    def get_button_position(button: chr) -> tuple[int, int]:
        y_pos = next(i for i in range(len(keypad)) if button in keypad[i])
        x_pos = next(i for i in range(len(keypad[y_pos])) if keypad[y_pos][i] == button)
        return x_pos, y_pos

    d = numeric_keypad_dict if keypad == numeric_keypad else directional_keypad_dict
    if (from_button, to_button) in d:
        return d[(from_button, to_button)]

    from_pos = get_button_position(from_button)
    to_pos = get_button_position(to_button)
    sequence = []

    while from_pos != to_pos:
        if from_pos[1] > to_pos[1]:
            from_pos = from_pos[0], from_pos[1] - 1
            sequence.append('^')
        elif from_pos[0] < to_pos[0]:
            from_pos = from_pos[0] + 1, from_pos[1]
            sequence.append('>')
        elif from_pos[1] < to_pos[1]:
            from_pos = from_pos[0], from_pos[1] + 1
            sequence.append('v')
        elif from_pos[0] > to_pos[0]:
            from_pos = from_pos[0] - 1, from_pos[1]
            sequence.append('<')

    d[(from_button, to_button)] = sequence
    return d[(from_button, to_button)]

def get_button_push_order(button_order: list[chr], keypad: list[list[chr]]) -> list[chr]:
    button_sequence_to_press = []
    last_button = 'A'
    for button in button_order:
        button_sequence_to_press.extend(move_to_button_sequence(last_button, button, keypad))
        button_sequence_to_press.append('A')
        last_button = button
    return button_sequence_to_press

def get_directional_button_permutations(sequence: list[list[chr]]) -> list[list[list[chr]]]:
    permutations = [[]]
    dir_list = []
    for c in sequence:
        if c != 'A':
            dir_list.append(c)
            continue

        new_permutation = []
        dir_permutations = set(itertools.permutations(dir_list))
        for dir_perm in dir_permutations:
            for perm in permutations:
                new_permutation.append(tuple(list(perm) + list(dir_perm) + ['A']))
        dir_list = []
        permutations = new_permutation
    return permutations

def calculate_code_complexities(codes: list[list[chr]]) -> int:
    result = 0
    for code in codes:
        min_length = None
        first_robot_sequence = get_button_push_order(code, numeric_keypad)
        fr_permutations = get_directional_button_permutations(first_robot_sequence)
        for fr_permutation in fr_permutations:
            second_robot_sequence = get_button_push_order(fr_permutation, directional_keypad)
            sr_permutations = get_directional_button_permutations(second_robot_sequence)
            for sr_permutation in sr_permutations:
                human_sequence = get_button_push_order(sr_permutation, directional_keypad)
                if min_length is None or min_length > len(human_sequence):
                    min_length = len(human_sequence)
                    #print(human_sequence)
                    #print(min_length)
                    #print(second_robot_sequence)
                    #print(first_robot_sequence)

        #print("".join(b if b != 'A' else 'A\t' for b in button_sequence))
        code_number = int("".join(code).replace("A", ""))
        #print(min_length, code_number, code_number * min_length)
        result += code_number * min_length
    return result


def parse_input(input_str: str, sample: bool = False) -> list[list[chr]]:
    with io.StringIO(input_str) as f:
        lines = [l.replace("\n", "") for l in f.readlines()]
        return [[s[0] for s in line] for line in lines]


year, day = 2024, 21


def solve_part_1(input_str: str, is_example_input: bool) -> str:
    return str(calculate_code_complexities(parse_input(input_str, sample=is_example_input)))


def solve_part_2(input_str: str, is_example_input: bool) -> str:
    return NotImplemented


if __name__ == '__main__':
    solve_parts(year, day, solve_part_1, solve_part_2)
