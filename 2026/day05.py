#!/usr/bin/python

# Advent of Code 2026 Day 05

import string
from collections import deque

avail_btns = []
seen = set()

def get_digits_as_int(s):
    i = ''.join(x for x in s if x in string.digits)
    return int(i)

def concat(**kwargs):
    display = kwargs["screen"]
    factor  = kwargs["factor"]
    if display == "0":
        return str(factor)
    return display + str(factor)

def mul(**kwargs):
    display = kwargs["screen"]
    factor  = kwargs["factor"]
    result = int(display) * factor
    return str(result)

def div(**kwargs):
    display = kwargs["screen"]
    factor  = kwargs["factor"]
    result = int(display) // factor
    return str(result)

def replace_by(**kwargs):
    display = kwargs["screen"]
    a = kwargs["a"]
    b = kwargs["b"]
    return display.replace(a, b)

def octal(**kwargs):
    display = kwargs["screen"]
    display = int(display)
    return oct(display)[2:]

def backspace(**kwargs):
    display = kwargs["screen"]
    new = display[:-1]
    if len(new) == 0:
        return "0"
    return new

def explore_to_depth(screen, depth, limit):
    global seen
    if depth > limit:
        return
    for button in avail_btns:
        i, func, kwargs = button
        kwargs["screen"] = screen
        next_screen = func(**kwargs)
        seen.add(int(next_screen))
        explore_to_depth(next_screen, depth + 1, limit)

def explore_full_space():
    global seen
    q = deque(["0"])
    while q:
        screen = q.popleft()
        for button in avail_btns:
            i, func, kwargs = button
            kwargs["screen"] = screen
            next_screen = func(**kwargs)
            next_screen = str(int(next_screen))
            if len(next_screen) <= 4:
                if next_screen not in seen:
                    q.append(next_screen)
                seen.add(next_screen)

if __name__ == "__main__":

    # Part 1 Solution
    with open("day05_input", "r") as infile:
        puzzle = infile.read().strip().split(' ')
    for index, entry in enumerate(puzzle):
        if "*" in entry:
            kwarg = {"factor" : get_digits_as_int(entry)}
            button = (index, mul, kwarg)
        elif "->" in entry:
            a, b = entry.split("->")
            a = a.strip("[")
            b = b.strip("]")
            kwarg = {"a" : a, "b" : b}
            button = (index, replace_by, kwarg)
        elif "/" in entry:
            kwarg = {"factor" : get_digits_as_int(entry)}
            button = (index, div, kwarg)
        elif "oct" in entry:
            button = (index, octal, {})
        elif "bksp" in entry:
            button = (index, backspace, {})
        else:
            kwarg = {"factor" : get_digits_as_int(entry)}
            button = (index, concat, kwarg)
        avail_btns.append(button)

    explore_to_depth("0", 0, 2)
    print(sum(seen))

    # Part 2 Solution
    seen = set()
    explore_full_space()
    print(sum(int(x) for x in seen))
