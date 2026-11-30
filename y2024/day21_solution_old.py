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

def calculate_code_complexities(codes: list[list[chr]]) -> int:
    result = 0
    for code in codes:
        first_robot_sequence = get_button_push_order(code, numeric_keypad)
        second_robot_sequence = get_button_push_order(first_robot_sequence, directional_keypad)
        human_sequence = get_button_push_order(second_robot_sequence, directional_keypad)

        print(human_sequence)
        print(second_robot_sequence)
        print(first_robot_sequence)
        #print("".join(b if b != 'A' else 'A\t' for b in button_sequence))
        code_number = int("".join(code).replace("A", ""))
        sequence_length = len(human_sequence)
        print(sequence_length, code_number, code_number * sequence_length)
        result += code_number * sequence_length
    return result


def parse_input(sample: bool = False) -> list[list[chr]]:
    file_to_open = "input.txt" if not sample else "sample_input.txt"
    with open(file_to_open) as f:
        lines = [l.replace("\n", "") for l in f.readlines()]
        return [[s[0] for s in line] for line in lines]

if __name__ == "__main__":
    parsed_input = parse_input(sample=True)
    print(parsed_input)

    total_code_complexity = calculate_code_complexities(parsed_input)
    print(total_code_complexity, 126384)
