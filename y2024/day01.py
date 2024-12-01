from collections import defaultdict


def get_total_distance(left: list, right: list) -> int:
    assert len(left) == len(right)
    left.sort()
    right.sort()

    difference = sum(abs(left[i] - right[i]) for i in range(len(left)))
    return difference

def get_similarity_score(left: list, right: list) -> int:
    assert len(left) == len(right)
    right_count_dict = defaultdict(int)
    for n in right:
        right_count_dict[n] += 1

    similarity = sum(n*right_count_dict[n] for n in left if n in right_count_dict)
    return similarity

def parse_input() -> tuple[list[int], list[int]]:
    left_list = []
    right_list = []
    with open("input.txt") as f:
        lines = f.readlines()
        for line in lines:
            l_split = line.split("   ")
            left_list.append(int(l_split[0]))
            right_list.append(int(l_split[1]))
    return left_list, right_list

if __name__ == "__main__":
    left_list = [3,4,2,1,3,3]
    right_list = [4,3,5,3,9,3]
    left_list, right_list = parse_input()

    total_distance = get_total_distance(left_list, right_list)
    print("Total Distance:",total_distance)
    similarity_score = get_similarity_score(left_list, right_list)
    print("Similarity Score:", similarity_score)