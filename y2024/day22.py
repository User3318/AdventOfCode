import io
from collections import defaultdict

from aoc import solve_parts


def next_secret_number(secret_number: int) -> int:
    mix_and_prune = lambda s,m : (s^m) % 16777216

    secret_number = mix_and_prune(secret_number, secret_number * 64)
    secret_number = mix_and_prune(secret_number, secret_number // 32)
    secret_number = mix_and_prune(secret_number, secret_number * 2048)
    return secret_number

def sum_secret_numbers(secret_numbers: list[int], step_count = 1) -> int:
    sum_of_secret_numbers = 0
    for secret_number in secret_numbers:
        for step in range(step_count):
            secret_number = next_secret_number(secret_number)
        sum_of_secret_numbers += secret_number
    return sum_of_secret_numbers

def calculate_price_list(secret_numbers: list[int], step_count = 1) -> list[list[int]]:
    price_list = []
    for secret_number in secret_numbers:
        prices = [secret_number % 10]
        for i in range(step_count):
            secret_number = next_secret_number(secret_number)
            prices.append(secret_number % 10)
        price_list.append(prices)
    return price_list

def calculate_price_changes(prices: list[list[int]]) -> list[list[int]]:
    price_changes = []
    for price_list in prices:
        price_change = []
        for i in range(1,len(price_list)):
            prev_price, current_price = price_list[i-1], price_list[i]
            price_change.append(current_price - prev_price)
        price_changes.append(price_change)
    return price_changes

def find_maximum_selling_price(secret_numbers: list[int], step_count = 1) -> int:
    price_list = calculate_price_list(secret_numbers, step_count)
    price_change_list = calculate_price_changes(price_list)

    combined_dict = defaultdict(int)
    for prices, price_changes in zip(price_list,price_change_list):
        price_dict = {}
        for price_idx in range(3,len(price_changes)):
            change_tuple = tuple(price_changes[price_idx-3:price_idx+1])
            if change_tuple not in price_dict:
                price_dict[change_tuple] = prices[price_idx+1]
        for t,p in price_dict.items():
            combined_dict[t] += p
    return max(combined_dict.values())

def parse_input(input_str: str, sample: bool = False) -> list[int]:
    with io.StringIO(input_str) as f:
        lines = [l.replace("\n", "") for l in f.readlines()]
        return [int(line) for line in lines]


year, day = 2024, 22


def solve_part_1(input_str: str, is_example_input: bool) -> str:
    return str(sum_secret_numbers(parse_input(input_str, sample=is_example_input), 2000))


def solve_part_2(input_str: str, is_example_input: bool) -> str:
    return str(find_maximum_selling_price(parse_input(input_str, sample=is_example_input), 2000))


if __name__ == '__main__':
    solve_parts(year, day, solve_part_1, solve_part_2)
