from copy import deepcopy

WALL = -1
FLOOR = None
START = 0
END = -2

class Coordinate:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def manhattan_distance(self, other) -> int:
        return abs(self.x - other.x) + abs(self.y - other.y)
    def in_range(self, maze: list[list[int]]) -> bool:
        return -1 < self.x < len(maze[0]) and -1 < self.y < len(maze)
    def get(self, l: list[list[int]]) -> int:
        return l[self.y][self.x]
    def get_neighbor_coords(self) -> set['Coordinate']:
        return {Coordinate(self.x+1,self.y), Coordinate(self.x-1,self.y),
                Coordinate(self.x,self.y+1), Coordinate(self.x,self.y-1)}

    def __hash__(self) -> int:
        return hash((self.x, self.y))
    def __eq__(self, other) -> bool:
        if type(other) is not Coordinate:
            return False
        return self.x == other.x and self.y == other.y
    def __lt__(self, other: 'Coordinate') -> bool:
        return self.y < other.y or self.x < other.x
    def __str__(self):
        return f'[{self.x},{self.y}]'
    def __repr__(self):
        return self.__str__()

def get_start_and_end(maze : list[list[chr]]) -> tuple[Coordinate, Coordinate]:
    start, end = None, None
    for y, row in enumerate(maze):
        for x, n in enumerate(row):
            if n == START:
                start = Coordinate(x, y)
            if n == END:
                end = Coordinate(x, y)
    return start, end

def replace_floor_with_path_time(maze : list[list[int]], start: Coordinate, end: Coordinate) -> None:
    coord = start
    path_length = 0

    maze[start.y][start.x] = path_length
    while coord != end:
        neighbor_coords = coord.get_neighbor_coords()
        next_floor_coord = next((nc for nc in neighbor_coords if nc.get(maze) == FLOOR or nc == end))
        path_length += 1
        maze[next_floor_coord.y][next_floor_coord.x] = path_length
        coord = next_floor_coord

def get_cheats_from_position(maze: list[list[int]], coord: Coordinate, max_distance) -> dict[tuple[Coordinate, Coordinate], int]:
    cheats = {}
    #checks some distances that are too wide, but close enough...
    for x in range(coord.x - max_distance, coord.x + max_distance + 1):
        for y in range(coord.y - max_distance, coord.y + max_distance + 1):
            c = Coordinate(x, y)
            if not c.in_range(maze):
                continue

            distance = coord.manhattan_distance(c)
            if distance <= max_distance and  c.get(maze) > WALL:
                time_saved = (coord.get(maze) - c.get(maze)) - distance
                if time_saved > 0:
                    cheats[(coord, c)] = time_saved
    return cheats


def get_cheat_paths(maze : list[list[int]], max_cheat_distance: int) -> dict[tuple[Coordinate, Coordinate], int]:
    cheat_paths = {}
    for y, row in enumerate(maze):
        for x, n in enumerate(row):
            if n != WALL:
                cheat_paths_at_pos = get_cheats_from_position(maze, Coordinate(x, y), max_cheat_distance)
                cheat_paths |= cheat_paths_at_pos.items()
    return cheat_paths

def get_number_of_cheat_paths(maze : list[list[int]], max_cheat_distance: int, min_time_save : int) -> int:
    start, end = get_start_and_end(maze)
    replace_floor_with_path_time(maze, start, end)
    #print("Normal path length:", end.get(maze))

    cheat_paths = get_cheat_paths(maze, max_cheat_distance)
    return sum(time_saved >= min_time_save for time_saved in cheat_paths.values())

def parse_input(sample : bool = False) -> list[list[int]]:
    file_to_open = "input.txt" if not sample else "sample_input.txt"
    with open(file_to_open) as f:
        lines = [l.replace("\n", "") for l in f.readlines()]
        get_int = lambda c: {'#':WALL, '.':FLOOR, 'S':START, 'E':END}[c]
        return [[get_int(s[0]) for s in line] for line in lines]


if __name__ == "__main__":
    parsed_input = parse_input(sample=False)
    simple_cheat_amount = get_number_of_cheat_paths(deepcopy(parsed_input), 2, 100)
    advanced_cheat_amount = get_number_of_cheat_paths(parsed_input, 20, 100)

    print("Simple cheat path count:", simple_cheat_amount)
    print("Advanced cheat path count:", advanced_cheat_amount)
