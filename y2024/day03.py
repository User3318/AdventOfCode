def parse_input(sample : bool = False) -> list[list[int]]:
    file_to_open = "input.txt" if not sample else "sample_input.txt"
    with open(file_to_open) as f:
        lines = f.readlines()
        return [[[int(s) for s in line.split(" ")] for line in lines]]

if __name__ == "__main__":
    input_list = parse_input()
    print(input_list)
