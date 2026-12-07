#!/usr/bin/env python3
# -*- coding: utf-8 -*-


from aoc import *

# part 1
g = defaultdict(set)
for l in ls:
    a, b = l.split("-")
    bs = set(b.split(","))
    g[a] |= bs
    for b in bs:
        g[b].add(a)

first = next(k for k, v in g.items() if len(v) == 2)
gd = {(0, 0): first}
vis = {first}
for x in count(1):
    prev = gd[(x - 1, 0)]
    ops = g[prev] - vis
    for op in ops:
        if len(g[op]) == 4:
            continue
        vis.add(op)
        gd[(x, 0)] = op
        break
    if x > 1 and len(g[op]) == 2:
        break
mx = x
for y in range(1, mx + 1):
    prev = gd[(0, y - 1)]
    ops = g[prev] - vis
    for op in ops:
        vis.add(op)
        gd[(0, y)] = op
        break
    for x in range(1, mx + 1):
        prev = gd[(x - 1, y)]
        ops = g[prev] - vis
        for op in ops:
            if len(g[op] & vis) != 2:
                continue
            vis.add(op)
            gd[(x, y)] = op
            break
md = mx // 2
sm(gd[(md, md)])


# part 2
base = np.array([[gd[(x, y)] for x in range(mx + 1)] for y in range(mx + 1)])
for do_transpose, rotation in product((False, True), range(4)):
    curr = base
    if do_transpose:
        curr = curr.T
    if rotation:
        curr = np.rot90(curr, rotation)
    x1, y1 = np.argwhere(curr == "1")[0]
    dx, dy = x1 - 47, y1 - 30
    x2, y2 = np.argwhere(curr == "2")[0]
    if x2 - 29 != dx or y2 - 59 != dy:
        continue
    x3, y3 = np.argwhere(curr == "3")[0]
    if x3 - 56 != dx or y3 - 35 != dy:
        continue
    xr, yr = np.argwhere(curr == "2026")[0]
    sm(f"{xr - dx},{yr - dy}")
    break
