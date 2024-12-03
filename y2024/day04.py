def parse_input(sample : bool = False) -> str:
    file_to_open = "input.txt" if not sample else "sample_input.txt"
    with open(file_to_open) as f:
        return f.read()

if __name__ == "__main__":
    input_string = parse_input(sample=True)
    print(input_string)
