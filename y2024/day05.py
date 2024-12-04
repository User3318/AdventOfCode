def parse_input(sample : bool = False) -> list[list[chr]]:
    file_to_open = "input.txt" if not sample else "sample_input.txt"
    with open(file_to_open) as f:
        return [[c for c in s.replace("\n","")] for s in f.readlines()]

if __name__ == "__main__":
    input_string = parse_input(sample=True)
    print(input_string)
