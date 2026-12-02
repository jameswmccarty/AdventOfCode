#!/usr/bin/python

# Advent of Code 2026 Day 01

import math
from collections import defaultdict

if __name__ == "__main__":

    # Part 1 Solution
    with open("day01_input", "r") as infile:
        data = map(int, infile.read().strip().split())
    counts = defaultdict(int)
    for item in data:
        counts[item] += 1
    ordered = sorted((v,k) for k,v in counts.items())

    p1 = math.prod(x[1] for x in ordered[-3:])
    print(p1)

    # Part 2 Solution
    p2 = math.prod(x[1] for x in ordered[0:3])
    print(p2)
