def parse_input(sample : bool = False) -> list[str]:
    file_to_open = "input.txt" if not sample else "sample_input.txt"
    with open(file_to_open) as f:
        lines = f.readlines()
        return lines

if __name__ == "__main__":
    parsed_lines = parse_input(sample=False)
    print(parsed_lines)