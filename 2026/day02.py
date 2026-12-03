#!/usr/bin/python

# Advent of Code 2026 Day 02

waypoints = "roygbv"

if __name__ == "__main__":

    # Part 1 Solution
    with open("day02_input", "r") as infile:
        path = infile.read().strip()
    index = 0
    traveled = 0
    for waypoint in path:
        segment = waypoints[index+1:] + waypoints
        dist = segment.index(waypoint) + 1
        traveled += dist
        index = waypoints.index(waypoint)
    print(traveled)

    # Part 2 Solution
    traveled = 6
    current = "r"
    while path:
        traveled += 6 * (path.count(current) - 1)
        path = path.replace(current,'')
        next_max = 0
        best_char = None
        index = waypoints.index(current)
        for candidate in set(path):
            segment = waypoints[index+1:] + waypoints
            dist = segment.index(candidate) + 1
            if dist > next_max:
                next_max = dist
                best_char = candidate
        current = best_char
        traveled += next_max
    print(traveled)
