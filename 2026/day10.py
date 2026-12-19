#!/usr/bin/python

# Advent of Code 2026 Day 10

from collections import deque
import math

paths = set()
robots = []
shelters = set()

def bfs_bot(pos):
    global paths, shelters
    steps = 0
    seen = set()
    x, y = pos
    seen.add((x, y))
    q = deque()
    q.append((steps, (x,y)))
    while q:
        steps, pos = q.popleft()
        x, y = pos
        if pos in shelters:
            shelters.discard(pos)
            return steps
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nx, ny = x+dx, y+dy
            if (nx, ny) in paths and (nx, ny) not in seen:
                q.append((steps + 1, (nx, ny)))
                seen.add((nx, ny))


if __name__ == "__main__":

    orig_shelters = set()

    # Part 1 Solution
    y = 0
    region = set()
    with open("day10_input", "r") as infile:
        for line in infile:
            if len(line.strip()) == 0:
                robots.append(region)
                region = set()
            for x, char in enumerate(line.strip()):
                if char == "@":
                   region.add((x,y))
                   paths.add((x,y))
                if char == ".":
                    paths.add((x,y))
                if char == "S":
                    paths.add((x,y))
                    shelters.add((x,y))
            y += 1
    robots.append(region)

    totals = []

    for block in robots:
        step_counts = []
        for robot in block:
            step_counts.append(bfs_bot(robot))
        totals.append(sum(step_counts))
    print(math.prod(totals))
    # Part 2 Solution
