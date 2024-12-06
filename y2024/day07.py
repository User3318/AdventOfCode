def parse_input(sample : bool = False) -> list[list[chr]]:
    file_to_open = "input.txt" if not sample else "sample_input.txt"
    with open(file_to_open) as f:
        lines = f.readlines()
        return [[*line.replace("\n","")] for line in lines]

if __name__ == "__main__":
    parsed_input = parse_input(sample=False)
    print(parsed_input)
