import heapq


class Position:
    def __init__(self, coordinate: tuple[int, int], direction: tuple[int, int], score: int, prev_best_pos: set['Position']):
        self.coordinate = coordinate
        self.direction = direction
        self.score = score
        self.prev_best_pos = prev_best_pos

    def x(self):
        return self.coordinate[0]
    def y(self):
        return self.coordinate[1]
    def x_dir(self):
        return self.direction[0]
    def y_dir(self):
        return self.direction[1]

    def get_next_positions(self, maze: list[list[chr]]) -> list['Position']:
        next_positions = []
        c = maze[self.y() + self.y_dir()][self.x() + self.x_dir()]
        if c != '#':
            next_positions.append(Position((self.x() + self.x_dir(), self.y() + self.y_dir()), self.direction, self.score+1, {self}))
        if self.x_dir() == 0:
            if maze[self.y()][self.x()+1] != '#':
                next_positions.append(Position(self.coordinate, (1,0), self.score + 1000, {self}))
            if maze[self.y()][self.x() - 1] != '#':
                next_positions.append(Position(self.coordinate, (-1, 0), self.score + 1000, {self}))
        else:
            if maze[self.y()+1][self.x()] != '#':
                next_positions.append(Position(self.coordinate, (0, 1), self.score + 1000, {self}))
            if maze[self.y()-1][self.x()] != '#':
                next_positions.append(Position(self.coordinate, (0, -1), self.score + 1000, {self}))
        return next_positions

    def __str__(self):
        dir_symbol = {(1,0): ">", (-1,0): "<", (0,-1): "^", (0,1): "v"}[self.direction]
        return f"({self.x()}, {self.y()}, {dir_symbol})"

    def __lt__(self, other):
        return self.score < other.score
    def __hash__(self):
        return hash((self.coordinate, self.direction))
    def __eq__(self, other):
        return self.coordinate == other.coordinate and self.direction == other.direction


def find_start_and_end_pos(maze: list[list[chr]]) -> tuple[Position, set[Position]]:
    start = None
    end = None
    for y in range(len(maze)):
        for x in range(len(maze[y])):
            if maze[y][x] == 'S':
                start = Position((x, y), (1,0), 0, set())
                if end is not None:
                    return start, end
            if maze[y][x] == 'E':
                end = set()
                for direction in ((1,0), (-1,0), (0,-1), (0,1)):
                    end.add(Position((x, y), direction, -1, set()))
                if start is not None:
                    return start, end

def get_path_positions(end_positions: set[Position]) -> set[tuple[int, int]]:
    path_positions = set()
    worklist = end_positions.copy()
    while len(worklist) > 0:
        position = worklist.pop()
        path_positions.add(position.coordinate)
        worklist.update(position.prev_best_pos)
    return path_positions

def get_score_of_best_path(maze: list[list[chr]]) -> tuple[int, int]:
    start_position, end_positions = find_start_and_end_pos(maze)
    closed_positions = dict()
    open_positions = [start_position]
    found_end_positions = []
    while len(open_positions) > 0:
        position = heapq.heappop(open_positions)
        if len(found_end_positions) > 0 and position.score > found_end_positions[0].score:
            break

        if position in closed_positions:
            if closed_positions[position].score == position.score:
                closed_positions[position].prev_best_pos.update(position.prev_best_pos)
        else:
            closed_positions[position] = position
            if position in end_positions:
                found_end_positions.append(position)
                continue

            new_positions = position.get_next_positions(maze)
            for new_pos in new_positions:
                heapq.heappush(open_positions, new_pos)

    path_positions = get_path_positions(set(found_end_positions))
    return found_end_positions[0].score, len(path_positions)

def parse_input(sample : bool = False) -> list[list[chr]]:
    file_to_open = "input.txt" if not sample else "sample_input.txt"
    with open(file_to_open) as f:
        lines = [l.replace("\n", "") for l in f.readlines()]
        return [[c for c in line] for line in lines]

if __name__ == "__main__":
    parsed_input = parse_input(sample=False)
    best_path_score, path_position_count = get_score_of_best_path(parsed_input)
    print("Score of best path:", best_path_score)
    print("Best seating tiles count:", path_position_count)
