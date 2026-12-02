#!/usr/bin/env python3
# -*- coding: utf-8 -*-


from aoc import *

# part 1
s = "roygbv"
d = defaultdict(dict)
for i, c1 in enumerate(s):
    for j, c2 in enumerate(s):
        d[c1][c2] = (j - i - 1) % 6 + 1
t = 0
curr = "r"
for c in dt:
    t += d[curr][c]
    curr = c
sm(t)


# part 2
rs = s[0] + s[:0:-1]
ct = Counter(dt)
dt = "".join(c * ct[c] for c in rs)
t = 0
curr = "r"
for c in dt:
    t += d[curr][c]
    curr = c
sm(t)
