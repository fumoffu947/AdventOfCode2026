"""Day 2: Fulminating Farmland

https://adventofcode.com/2026/day/2
"""

DAY = 2


def count_next_steps(curr_pos: int, next_waypoint: str, waypoints: dict[str, int]) -> tuple[int, int]:
    next_pos = waypoints[next_waypoint]
    if curr_pos < next_pos:
        return next_pos, next_pos - curr_pos
    else:
        return next_pos, next_pos + len(waypoints) - curr_pos


def get_longest_step(curr_char: str, waypoints: dict[str, int], sorted_waypoints_count: list[tuple[str, int]]) -> tuple[bool, str]:
    curr_pos = waypoints[curr_char]
    if sorted_waypoints_count[curr_pos][1] > 0:
        sorted_waypoints_count[curr_pos] = sorted_waypoints_count[curr_pos][0], sorted_waypoints_count[curr_pos][1] - 1
        return True, sorted_waypoints_count[curr_pos][0]
    next_best = (curr_pos - 1) % len(waypoints)
    while next_best != curr_pos:
        if sorted_waypoints_count[next_best][1] > 0:
            sorted_waypoints_count[next_best] = sorted_waypoints_count[next_best][0], sorted_waypoints_count[next_best][1] - 1
            return True, sorted_waypoints_count[next_best][0]
        next_best = (next_best - 1) % len(waypoints)
    return False, ""


def create_longest_walk(program: str, waypoints: dict[str, int]) -> str:
    waypoints_count = {}
    for key in waypoints:
        waypoints_count[key] = 0
    for char in program:
        waypoints_count[char] = waypoints_count.get(char, 0) + 1

    curr_char = "r"
    resulting_program = ""
    still_left = True
    sorted_waypoints_count = sorted(waypoints_count.items(), key=lambda item: waypoints[item[0]])
    while still_left:
        still_left, curr_char = get_longest_step(curr_char, waypoints, sorted_waypoints_count)
        resulting_program += curr_char
    return resulting_program



def solve(file):
    program = [line.strip() for line in file.readlines() if len(line.strip()) > 0][0]

    waypoints = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

    total_steps = 0
    curr_pos = 0
    for char in program:
        curr_pos, steps = count_next_steps(curr_pos, char, waypoints)

        total_steps += steps

    longest_program = create_longest_walk(program, waypoints)
    longest_total_steps = 0
    curr_pos = 0
    for char in longest_program:
        curr_pos, steps = count_next_steps(curr_pos, char, waypoints)

        longest_total_steps += steps

    print(f"Total number of steps: {total_steps}")
    print(f"Total number of steps for the longest program is: {longest_total_steps}")
