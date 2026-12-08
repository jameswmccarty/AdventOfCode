#!/usr/bin/python

# Advent of Code 2026 Day 07

resolved = dict()
instructions = dict()

def midpoint(a, b):
    x1, y1 = resolve(a)
    x2, y2 = resolve(b)
    return (x1 + x2) / 2, (y1 + y2) / 2

def calc_delta(dx, dy, pt):
    x, y = resolve(pt)
    return x + dx, y + dy

def resolve(pt):
    if pt in resolved:
        return resolved[pt]
    rule = instructions[pt]
    if "at" in rule:
        _, coord = rule.split(" at ")
        x, y = map(int, coord.strip().split(","))
    elif "from" in rule:
        _, offset = rule.split(" is ")
        delta, ref = offset.split(" from ")
        dx, dy = map(int, delta.split(","))
        x, y = calc_delta(dx, dy, ref)
    elif "between" in rule:
        _, refs = rule.split(" between ")
        a, b = refs.split(" and ")
        x, y = midpoint(a, b)
    resolved[pt] = (x, y)
    return resolved[pt]

if __name__ == "__main__":

    # Part 1 Solution
    with open("day07_input", "r") as infile:
        for line in infile:
            ref = line.split(" ")[0]
            instructions[ref] = line.strip()
    loc = resolve("SHOVEL")
    print(','.join(str(x) for x in map(int, loc)))
