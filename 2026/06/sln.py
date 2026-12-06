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
    x1, y1 = np.asarray(curr == "1").nonzero()
    dx, dy = x1[0] - 47, y1[0] - 30
    x2, y2 = np.asarray(curr == "2").nonzero()
    if x2[0] - 29 != dx or y2[0] - 59 != dy:
        continue
    x3, y3 = np.asarray(curr == "3").nonzero()
    if x3[0] - 56 != dx or y3[0] - 35 != dy:
        continue
    xr, yr = np.asarray(curr == "2026").nonzero()
    sm(f"{xr[0] - dx},{yr[0] - dy}")
    break
