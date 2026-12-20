#!/usr/bin/python

# Advent of Code 2026 Day 11

def process(line, acc):
    line = line.split()
    if "if" in line:
        if ">" in line and not acc > int(line[-1]):
            return acc
        if "<" in line and not acc < int(line[-1]):
            return acc
    if "+" in line:
        return acc + int(line[4])
    return int(line[2]) - acc

if __name__ == "__main__":


    # Part 1 Solution
    with open("day11_input", "r") as infile:
        instructions = [line.strip() for line in infile]
    acc = 2026
    for line in instructions:
        acc = process(line, acc)
    print(acc)

    # Part 2 Solution

