#!/usr/bin/python

# Advent of Code 2026 Day 08

def round(current, n):
    return current[n:n+n+1][::-1]

seen = set()

if __name__ == "__main__":

    # Part 1 Solution
    with open("day08_input", "r") as infile:
        _, seed = infile.readline().strip().split()
        start = int(infile.readline().strip().split()[-1])
        length = int(infile.readline().strip().split()[-1])

    current = seed
    n = 0
    while len(current) < start + length:
        current += round(current, n)
        n += 1
    print(current[start-1:start+length-1])
