WAYPOINTS: str = "roygbv"
WAYPOINT_INDICES: dict[str, int] = {waypoint: i for i, waypoint in enumerate(WAYPOINTS)}


def waypoint_distance(start: str, end: str) -> int:
    start_index: int = WAYPOINT_INDICES[start]
    end_index: int = WAYPOINT_INDICES[end]

    if end_index <= start_index:
        end_index += len(WAYPOINTS)

    return end_index - start_index


def program_distance(program: str) -> int:
    program = "r" + program

    sum: int = 0
    for i, _ in enumerate(program[:-1]):
        sum += waypoint_distance(program[i], program[i + 1])

    return sum


assert program_distance("roygbv") == 11
assert program_distance("vbgyor") == 30
assert program_distance("vvvvvv") == 35

with open("input_day2.txt") as f:
    program: str = f.read().strip()

print(program_distance(program))


# Part Two


def get_farthest(waypoint: str, options: list[str]) -> int:
    return max(
        enumerate(waypoint_distance(waypoint, option) for option in options),
        key=lambda i: i[1],
    )[0]


def get_max_distance(program: str) -> int:
    rearrangement: str = "r"

    waypoints_count: dict[str, int] = {}
    for waypoint in program:
        waypoints_count[waypoint] = waypoints_count.get(waypoint, 1) + 1

    unique_waypoints: list[str] = list(waypoints_count.keys())

    while unique_waypoints:
        next = unique_waypoints.pop(get_farthest(rearrangement[-1], unique_waypoints))
        rearrangement += next * (waypoints_count[next] - 1)

    return program_distance(rearrangement[1:])


print(get_max_distance(program))
