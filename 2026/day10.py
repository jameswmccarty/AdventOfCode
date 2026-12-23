#!/usr/bin/python

# Advent of Code 2026 Day 10

from collections import deque
import heapq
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
            return steps
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nx, ny = x+dx, y+dy
            if (nx, ny) in paths and (nx, ny) not in seen:
                q.append((steps + 1, (nx, ny)))
                seen.add((nx, ny))

def heuristic(bots):
    return math.prod(bfs_bot(b)**2 for b in bots)

def group_bfs(bots):
    global paths, shelters
    steps = 0
    seen = set()
    q = deque()
    q.append((steps, tuple(sorted(bots))))
    seen.add(hash(tuple(sorted(bots))))
    while q:
        steps, bots = q.popleft()
        if all(pos in shelters for pos in bots):
            return steps
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            new_group = []
            for x,y in bots:
               if (x + dx, y + dy) in paths:
                   new_group.append((x + dx, y + dy))
               else:
                   new_group.append((x, y))
            if hash(tuple(sorted(new_group))) not in seen:
                seen.add(hash(tuple(sorted(new_group))))
                q.append((steps+1, tuple(sorted(new_group))))

def group_heap(bots):
    global paths, shelters
    steps = 0
    start_dists = heuristic(bots)
    print("start_dists", start_dists)
    seen = set()
    q = []
    heapq.heappush(q, (start_dists, steps, bots))
    seen.add(hash(tuple(sorted(bots))))
    while q:
        measure, steps, bots = heapq.heappop(q)
        if all(pos in shelters for pos in bots):
            return steps
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            new_group = []
            for x,y in bots:
               if (x+dx, y+dy) in paths:
                   new_group.append((x+dx, y+dy))
               else:
                   new_group.append((x,y))
            if hash(tuple(sorted(new_group))) not in seen:
                seen.add(hash(tuple(sorted(new_group))))
                dists = heuristic(new_group)
                heapq.heappush(q, ((dists*steps, steps+1, tuple(sorted(new_group)))))

if __name__ == "__main__":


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
    # Used a combination of group_bfs and heap search with modified heuristics to determine lowest counts
    step_count = []
    for block in robots:
        step_count.append(group_bfs(block))
        print(step_count)
    print(math.prod(step_count))
