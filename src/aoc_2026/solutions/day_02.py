from collections import Counter


def _calculate_distance(waypoint_from, waypoint_to):
    WAYPOINTS = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

    distance = WAYPOINTS[waypoint_to] - WAYPOINTS[waypoint_from]
    if distance < 1:
        distance += 6
    return distance


def part_one(program: str):
    distance_sum = 0
    current = "r"

    for instruction in program.strip():
        distance = _calculate_distance(current, instruction)
        distance_sum += distance
        current = instruction

    return distance_sum


def part_two(program: str):
    waypoint_counts = Counter(program.strip())

    distance_sum = 0
    current = "r"

    if waypoint_counts["r"]:
        distance_sum += 6 * waypoint_counts["r"]

    for waypoint in "vbgyo":
        if waypoint_counts[waypoint]:
            distance_sum += _calculate_distance(current, waypoint)
            distance_sum += 6 * (waypoint_counts[waypoint] - 1)
            current = waypoint

    return distance_sum
