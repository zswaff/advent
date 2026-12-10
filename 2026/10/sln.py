#!/usr/bin/env python3
# -*- coding: utf-8 -*-


from aoc import *

# part 1
DS = ((0, -1), (1, 0), (0, 1), (-1, 0))
r = 1
for s in ss:
    g = gr(s)
    mxx, mxy = max(g)
    lv = 0
    ri = 0
    for x in range(1, mxx + 1):
        if not all(g[(x, y)] == "#" for y in range(mxy + 1)):
            continue

        class State(BaseSearchState):
            def __init__(self, x, y, dist):
                super().__init__()
                self.x = x
                self.y = y
                self.dist = dist

            def is_valid(self):
                return g[self.p] != "#"

            def is_finished(self):
                return g[self.p] == "S"

            def get_neighbors(self):
                return [State(self.x + dx, self.y + dy, self.dist + 1) for dx, dy in DS]

        ri += State(lv + 1, 1, 0).search().distance
        lv = x
    r *= ri
sm(r)

# part 2
r = 1
for s in ss:
    g = gr(s)
    mxx, mxy = max(g)
    st = tuple((x, 1) for x in range(mxx + 1) if g[(x, 1)] == "@")
    fn = tuple((x, mxy - 1) for x in range(mxx + 1) if g[(x, mxy - 1)] == "S")

    ds = dict.fromkeys(fn, 0)
    q = list(fn)
    while q:
        x, y = q.pop()
        for dx, dy in DS:
            p = x + dx, y + dy
            if g[p] != "#" and p not in ds:
                ds[p] = ds[x, y] + 1
                q.append(p)

    class State(BaseSearchState):
        def __init__(self, ps, dist):
            super().__init__()
            self.ps = ps
            self.dist = dist

        def is_finished(self):
            return self.ps == fn

        def get_neighbors(self):
            res = []
            for dx, dy in DS:
                nps = []
                for p in self.ps:
                    np = p[0] + dx, p[1] + dy
                    nps.append(np if g[np] != "#" else p)
                res.append(State(tuple(nps), self.dist + 1))
            return res

        def get_dist_to_finish_heuristic(self):
            return max(ds[p] for p in self.ps)

    r *= State(st, 0).search().distance
sm(r)
