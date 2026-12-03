#!/usr/bin/env python3
# -*- coding: utf-8 -*-


from aoc import *

# part 1
g = gr(fn=lambda x: x == "#")
mxx, mxy = max(g)
t = 0
for x in range(mxx):
    for y in range(mxy):
        if not g[(x, y)]:
            continue
        for d in range(1, min(mxx - x, mxy - y) + 1):
            if g[(x + d, y)] and g[(x + d, y + d)] and g[(x, y + d)]:
                t += 1
sm(t)


# part 2
t = 0
for x in range(mxx):
    for y in range(mxy):
        if not g[(x, y)]:
            continue
        for run in range(1, mxx - x + 1):
            for fall in range(0, mxy - y + 1):
                if (
                    g[(x + run, y + fall)]
                    and g.get((x + run - fall, y + fall + run), False)
                    and g.get((x - fall, y + run), False)
                ):
                    t += 1
sm(t)
