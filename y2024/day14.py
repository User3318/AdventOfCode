from copy import deepcopy


class Robot:
    def __init__(self, position: tuple[int, int], velocity: tuple[int, int]):
        self.pos = position
        self.vel = velocity
    def __str__(self):
        return f"R({self.pos[0]},{self.pos[1]}|>{self.vel[0]},{self.vel[1]})"
    def __repr__(self):
        return self.__str__()

    def simulate_n_seconds(self, seconds: int, map_size: tuple[int,int]):
        x,y = self.pos
        x = (x + self.vel[0]*seconds) % map_size[0]
        y = (y + self.vel[1]*seconds) % map_size[1]
        self.pos = (x,y)

def calculate_safety_factor(robots: list[Robot], map_size: tuple[int,int]) -> int:
    robot_count_per_quadrant = [0]*4
    halve_width, halve_height = map_size[0] // 2, map_size[1] // 2
    for robot in robots:
        if robot.pos[0] == halve_width or robot.pos[1] == halve_height:
            continue

        width_idx = 1 if robot.pos[0] > halve_width else 0
        height_idx = 1 if robot.pos[1] > halve_height else 0
        robot_count_per_quadrant[2*height_idx+width_idx] += 1

    safety_factor = 1
    for robot_count in robot_count_per_quadrant:
        safety_factor *= robot_count
    return safety_factor

def get_safety_factor_after_n_seconds(robots: list[Robot], map_size: tuple[int,int], seconds: int) -> int:
    for robot in robots:
        robot.simulate_n_seconds(seconds, map_size)
    return calculate_safety_factor(robots, map_size)

def print_map(robots: list[Robot], map_size: tuple[int,int]):
    lines = ['.'*map_size[0]]*map_size[1]
    for robot in robots:
        rx,ry = robot.pos
        lines[ry] = lines[ry][:rx] + '#' + lines[ry][rx + 1:]
    for line in lines:
        print(line)

def has_robot_layer_of_min_length(robots: list[Robot], map_size: tuple[int,int], min_layer_length: int) -> bool:
    lines = [[0 for _ in range(map_size[0])] for _ in range(map_size[1])]
    for robot in robots:
        x,y = robot.pos
        if lines[y][x] > 0:
            continue

        lines[y][x] = 1 if x == 0 else lines[y][x - 1] + 1
        if lines[y][x] >= min_layer_length:
            return True
        while x+1 < map_size[0]:
            if lines[y][x+1] > 0:
                lines[y][x+1] = lines[y][x] + 1
                if lines[y][x+1] >= min_layer_length:
                    return True
            else:
                break
            x += 1
    return False

def find_seconds_for_christmas_tree(robots: list[Robot], map_size: tuple[int,int], take_first_match=False, min_tree_layer_width = 10) -> int:
    res = None
    second = 0
    while res != 'c':
        if has_robot_layer_of_min_length(robots, map_size, min_tree_layer_width):
            if take_first_match:
                return second

            print_map(robots, map_size)
            print("Timestamp:", second)
            response = input("Looks like a tree(y,n)?")
            while response not in ("y", "n", "c"):
                response = input("Looks like a tree(y,n)?")
            if response == "y":
                return second

        for robot in robots:
            robot.simulate_n_seconds(1, map_size)
        second += 1

def parse_input(sample : bool = False) -> tuple[list[Robot], tuple[int, int]]:
    file_to_open = "input.txt" if not sample else "sample_input.txt"
    with open(file_to_open) as f:
        lines = [l.replace("\n", "") for l in f.readlines()]
        robots = []
        for l in lines:
            position = tuple(int(n) for n in l[l.index("p=")+2:l.index(" v=")].split(","))
            velocity = tuple(int(n) for n in l[l.index("v=") + 2:].split(","))
            robots.append(Robot(position, velocity))
        map_size = (101,103) if not sample else (11,7)
        return robots, map_size


if __name__ == "__main__":
    parsed_robots, input_map_size = parse_input(sample=False)

    safety_factor_after_100_seconds = get_safety_factor_after_n_seconds(deepcopy(parsed_robots), input_map_size, 100)
    seconds_for_christmas_tree = find_seconds_for_christmas_tree(parsed_robots, input_map_size, take_first_match=True)

    print_map(parsed_robots, input_map_size)

    print("Map safety factor:", safety_factor_after_100_seconds)
    print("Christmas Tree found after:", seconds_for_christmas_tree, "seconds")
