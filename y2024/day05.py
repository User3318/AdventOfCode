from collections import defaultdict

def get_ruleset_dict(rules: list[tuple[int,int]]) -> defaultdict[int, set]:
    is_before_ruleset: defaultdict[int, set] = defaultdict(set)
    for rule in rules:
        is_before_ruleset[rule[0]].add(rule[1])
    return is_before_ruleset

def is_update_correct(ruleset_dict: defaultdict[int, set], update: list[int]) -> bool:
    for i in range(len(update)):
        for afterpage in update[i + 1:]:
            if update[i] in ruleset_dict[afterpage]:
                return False
    return True

def get_median_sum_of_correct_updates(rules: list[tuple[int,int]], updates: list[list[int]]) -> int:
    ruleset_dict = get_ruleset_dict(rules)
    sum_res = 0
    for update in updates:
        if is_update_correct(ruleset_dict, update):
            sum_res += update[len(update)//2]
    return sum_res

def get_median_sum_of_fixed_updates(rules: list[tuple[int,int]], updates: list[list[int]]) -> int:
    ruleset_dict = get_ruleset_dict(rules)

    sum_res = 0
    for update in updates:
        if not is_update_correct(ruleset_dict, update):
            fixed_update = sorted(update, key=lambda page: len(ruleset_dict[page].intersection(set(update))),reverse=True)
            sum_res += fixed_update[len(fixed_update) // 2]
    return sum_res

def parse_input(sample : bool = False) -> tuple[list[tuple[int,int]], list[list[int]]]:
    file_to_open = "input.txt" if not sample else "sample_input.txt"
    with open(file_to_open) as f:
        lines = f.readlines()
        rule_lines = [line.replace("\n", "") for line in lines if '|' in line]
        rules = [(int(line[:line.index('|')]),int(line[line.index('|')+1:])) for line in rule_lines]
        update_lines = [line.replace("\n", "") for line in lines if ',' in line]
        updates = [[int(i) for i in line.split(',')] for line in update_lines]
        return rules, updates

if __name__ == "__main__":
    parsed_rules, parsed_updates = parse_input(sample=False)
    correct_middle_sum = get_median_sum_of_correct_updates(parsed_rules, parsed_updates)
    print("Median-Sum of correct updates:", correct_middle_sum)
    fixed_middle_sum = get_median_sum_of_fixed_updates(parsed_rules, parsed_updates)
    print("Median-Sum of fixed updates:", fixed_middle_sum)
