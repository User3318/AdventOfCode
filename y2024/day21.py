def parse_input(sample : bool = False) -> list[list[chr]]:
    file_to_open = "input.txt" if not sample else "sample_input.txt"
    with open(file_to_open) as f:
        lines = [l.replace("\n", "") for l in f.readlines()]
        return [[s[0] for s in line] for line in lines]

if __name__ == "__main__":
    parsed_input = parse_input(sample=True)
    print(parsed_input)
