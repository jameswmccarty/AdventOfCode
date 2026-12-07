#!/usr/bin/python

# Advent of Code 2026 Day 06

from collections import defaultdict
from collections import deque

lights = defaultdict(set)

def explore_step_count(node):
    seen = {node}
    q = deque([(node,0)])
    steps = 0
    while q:
        location, steps = q.popleft()
        if all(x in seen for x in lights[location]) or len(lights[location]) != 4:
            return steps
        for x in lights[location]:
            if x not in seen:
                seen.add(x)
                q.append((x, steps+1))
    return steps

def steps_from(start_light, target_light):
    seen = {start_light}
    q = deque([(0, start_light)])
    while q:
        steps, location = q.popleft()
        if location == target_light:
            return steps
        for x in lights[location]:
            if x not in seen:
                seen.add(x)
                q.append((steps+1, x))

def manhattan_boundary(pt, r):
    points = set()
    x, y = pt
    for i in range(-r, r+1):
        points.add((x+i, y+(r-abs(i))))
        points.add((x+i, y-(r-abs(i))))
    return points

def mh_dist(a, b):
    x1, y1 = a
    x2, y2 = b
    return abs(x1-x2) + abs(y1-y2)

def triangulate_poss(pt):
    a = steps_from(pt, "1")
    a_b = manhattan_boundary((47, 30), a)
    b = steps_from(pt, "2")
    b_b = manhattan_boundary((29, 59), b)
    c = steps_from(pt, "3")
    c_b = manhattan_boundary((56, 35), c)
    poss = a_b.intersection(b_b).intersection(c_b)
    return poss

if __name__ == "__main__":

    # Part 1 Solution
    with open("day06_input", "r") as infile:
        for line in infile:
            light, connected = line.strip().split('-')
            for entry in connected.split(','):
                lights[light].add(entry)
                lights[entry].add(light)

    most_steps = 0
    center_light = None
    for light in lights:
        step_count = explore_step_count(light)
        if step_count > most_steps:
            most_steps = step_count
            center_light = light
    print(center_light)

    # Part 2 Solution
    corners = [ k for k,v in lights.items() if len(v) == 2 ]
    #print("Corners",corners)
    c1_pts = triangulate_poss(corners[0])
    c2_pts = triangulate_poss(corners[1])
    c3_pts = triangulate_poss(corners[2])
    c4_pts = triangulate_poss(corners[3])

    d = steps_from(center_light, "2026")
    k1 = steps_from(center_light, corners[0])

    cent_c1 = set()
    for pt in c1_pts:
        cent_c1 = {*cent_c1, *manhattan_boundary(pt, k1)}
    cent_c2 = set()
    for pt in c2_pts:
        cent_c2 = {*cent_c2, *manhattan_boundary(pt, k1)}
    cent_c3 = set()
    for pt in c3_pts:
        cent_c3 = {*cent_c3, *manhattan_boundary(pt, k1)}
    cent_c4 = set()
    for pt in c4_pts:
        cent_c4 = {*cent_c4, *manhattan_boundary(pt, k1)}

    real_center_guess = cent_c1.intersection(cent_c2).intersection(cent_c3).intersection(cent_c4)
    
    #print("Guess Center", real_center_guess)

    p2_point = triangulate_poss("2026")
    constraint = manhattan_boundary(*real_center_guess, d)
    print(*p2_point.intersection(constraint))
