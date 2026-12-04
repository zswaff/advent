#!/usr/bin/env python3
# -*- coding: utf-8 -*-


from aoc import *

# part 1
t = 0
for l in ls:
    for i in range(1, len(l) + 1):
        x = {}
        for j, c in enumerate(l):
            if c == "?":
                continue
            m = j % i
            if m in x and x[m] != c:
                break
            x[m] = c
        else:
            t += i
            break
sm(t)

# part 2
l = "".join(ls)
for i in range(1, len(l) + 1):
    x = {}
    for j, c in enumerate(l):
        if c == "?":
            continue
        m = j % i
        if m in x and x[m] != c:
            break
        x[m] = c
    else:
        sm(i)
        break
