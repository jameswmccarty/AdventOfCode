#!/usr/bin/python

# Advent of Code 2026 Day 03

def mid_point(a, b):
    ax, ay = a
    bx, by = b
    return (ax + bx) / 2.0, (ay + by) / 2.0

def translate(pt, by):
    x, y = pt
    dx, dy = by
    return x - dx, y - dy

def rotate_90(pt):
    x, y = pt
    return (y, -x), (-y, x)

def get_square_corners(a, b):
    center = mid_point(a, b)
    offset = center[0] * -1, center[1] * -1
    a_trans = translate(a, center)
    c, d = rotate_90(a_trans)
    c1 = translate(c, offset)
    d1 = translate(d, offset)
    return (a, b, c1, d1)

if __name__ == "__main__":

    trees = set()
    y = 0
    # Part 1 Solution
    with open("day03_input", "r") as infile:
        for line in infile:
            map_dim_x = len(line.strip())
            for x, char in enumerate(line):
                if char == "#":
                    trees.add((x, y))
            y += 1
    min_x = min(t[0] for t in trees)
    max_x = max(t[0] for t in trees)
    span = max_x - min_x + 1

    square_count = 0
    for tree in trees:
        x, y = tree
        for side in range(1, span):
            if all(pt in trees for pt in ((x+side, y), (x, y+side), (x+side, y+side))):
                square_count += 1
    print(square_count)


    # Part 2 Solution
    seen = set()
    for a in trees:
        for b in trees:
            if a != b:
                corners = get_square_corners(a, b)
                if len({ x for x in corners}) == 4 and all(p in trees for p in corners):
                    seen.add(tuple(sorted(corners)))

    print(len(seen))
