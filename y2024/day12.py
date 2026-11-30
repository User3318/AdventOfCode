import io
from collections import defaultdict

from aoc import solve_parts


def get_regions(plants: list[list[chr]]) -> list[set[tuple[int, int]]]:
    height, width = len(plants), len(plants[0])
    d = defaultdict(list)
    for y in range(height):
        for x in range(width):
            plant_regions = d[plants[y][x]]
            local_region = {(x,y)}

            if x > 0:
                for i in range(len(plant_regions)-1,-1,-1):
                    if (x-1,y) in plant_regions[i]:
                        local_region.update(plant_regions.pop(i))
            if y > 0:
                for i in range(len(plant_regions)-1,-1,-1):
                    if (x, y-1) in plant_regions[i]:
                        local_region.update(plant_regions.pop(i))
            d[plants[y][x]].append(local_region)

    #reduce plant based lists of regions to garden list of regions
    regions = list()
    for plant_region in d.values():
        regions.extend(plant_region)
    return regions

def get_perimeter(region: set[tuple[int,int]]) -> int:
    perimeter = 0
    for plant in region:
        if (plant[0] - 1, plant[1]) not in region: # left neighbor is fence
            perimeter += 1
        if (plant[0] + 1, plant[1]) not in region: # right neighbor is fence
            perimeter += 1
        if (plant[0], plant[1] - 1) not in region: # top neighbor is fence
            perimeter += 1
        if (plant[0], plant[1] + 1) not in region: # bottom neighbor is fence
            perimeter += 1
    return perimeter

def get_side_count_perimeter(region: set[tuple[int,int]]) -> int:
    edge_count = 0
    edges = [((-1,0),(0,1),(-1,1)), # bottom left edge
             ((-1,0),(0,-1),(-1,-1)), # top left edge
             ((1,0),(0,1),(1,1)), # bottom right edge
             ((1,0),(0,-1),(1,-1))] # top right edge

    is_inner_edge = lambda h,v,d: h in region and v in region and d not in region
    is_outer_edge = lambda h,v,d: h not in region and v not in region
    for plant in region:
        for horizontal, vertical, diagonal in edges:
            h_edge = (plant[0] + horizontal[0], plant[1] + horizontal[1]) # horizontal edge neighbor
            v_edge = (plant[0] + vertical[0], plant[1] + vertical[1]) # vertical edge neighbor
            d_edge = (plant[0] + diagonal[0], plant[1] + diagonal[1]) # diagonal edge neighbor
            if is_inner_edge(h_edge, v_edge, d_edge) or is_outer_edge(h_edge, v_edge, d_edge):
                edge_count += 1
    return edge_count

def get_fence_price(plants: list[list[chr]], side_count_as_perimeter = False) -> int:
    regions = get_regions(plants)
    fence_price = 0
    for region in regions:
        area = len(region)
        perimeter = get_side_count_perimeter(region) if side_count_as_perimeter else get_perimeter(region)
        fence_price += area * perimeter
    return fence_price


def parse_input(input_str: str, sample: bool = False) -> list[list[chr]]:
    with io.StringIO(input_str) as f:
        lines = [l.replace("\n", "") for l in f.readlines()]
        return [[c for c in s ] for s in lines]


year, day = 2024, 12


def solve_part_1(input_str: str, is_example_input: bool) -> str:
    return str(get_fence_price(parse_input(input_str, sample=is_example_input)))


def solve_part_2(input_str: str, is_example_input: bool) -> str:
    return str(get_fence_price(parse_input(input_str, sample=is_example_input), True))


if __name__ == '__main__':
    solve_parts(year, day, solve_part_1, solve_part_2)
