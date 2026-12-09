#!/usr/bin/env python3
# -*- coding: utf-8 -*-


from aoc import *

# part 1
U, D, L, R = (0, -1), (0, 1), (-1, 0), (1, 0)
DIRS = [U, R, D, L]
CS = {
    "|": frozenset({U, D}),
    "-": frozenset({L, R}),
    "F": frozenset({R, D}),
    "7": frozenset({L, D}),
    "L": frozenset({U, R}),
    "J": frozenset({U, L}),
}
CSR = {v: k for k, v in CS.items()}
PS = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
g = gr()
mxx, mxy = max(g.keys())
q = [(0, 0), (mxx, 0), (0, mxy), (mxx, mxy)]
for (kx, ky), v in g.items():
    if v == ".":
        continue
    for dx, dy in DIRS:
        nk = kx + dx, ky + dy
        if g.get(nk) != ".":
            continue
        q.append(nk)
while q:
    k = q.pop()
    kx, ky = k
    if g[k] != ".":
        continue
    pos = set()
    req = set()
    for d in DIRS:
        dx, dy = d
        nk = kx + dx, ky + dy
        if nk not in g:
            continue
        v = g[nk]
        if v == "#":
            continue
        if v == ".":
            pos.add(d)
            continue
        if (-dx, -dy) in CS[v]:
            pos.add(d)
            req.add(d)
    assert len(req) <= 2
    assert len(pos) >= 2
    if len(req) < 2 and len(pos) > 2:
        continue
    g[k] = CSR[frozenset(req if len(req) == 2 else pos)]
    for dx, dy in DIRS:
        nk = kx + dx, ky + dy
        if g.get(nk) != ".":
            continue
        q.append(nk)
t = 0
for (kx, ky), v in g.items():
    if v in {"#", "."}:
        continue
    t += PS[v] * (1 + ky + kx * 1000)
sm(t)


# part 2
g = gr()
ks = [k for k, v in g.items() if v != "#"]
st = [(g, list(g))]
while st:
    g, q = st.pop()
    ok = True
    while q:
        k = q.pop()
        if g.get(k) != ".":
            continue
        kx, ky = k
        pos = set()
        req = set()
        for d in DIRS:
            dx, dy = d
            v = g.get((kx + dx, ky + dy), "#")
            if v == ".":
                pos.add(d)
            elif (-dx, -dy) in CS.get(v, ()):
                pos.add(d)
                req.add(d)
        if len(req) > 2 or len(pos) < 2:
            ok = False
            break
        if len(req) < 2 and len(pos) > 2:
            continue
        g[k] = CSR[frozenset(req if len(req) == 2 else pos)]
        for dx, dy in DIRS:
            nk = kx + dx, ky + dy
            if g.get(nk) == ".":
                q.append(nk)
    if not ok:
        continue

    q = [ks[0]]
    s = set(q)
    while q:
        k = q.pop()
        kx, ky = k
        for dx, dy in CS.get(g[k], DIRS):
            nk = kx + dx, ky + dy
            if nk in s:
                continue
            v = g.get(nk, "#")
            if v == "." or (-dx, -dy) in CS.get(v, ()):
                s.add(nk)
                q.append(nk)
    if len(s) != len(ks):
        continue

    k = next((k for k, v in g.items() if v == "."), None)
    if k is None:
        t = 0
        for (kx, ky), v in g.items():
            if v == "#":
                continue
            t += PS[v] * (1 + ky + kx * 1000)
        sm(t)
        break
    kx, ky = k
    pos = set()
    req = set()
    for d in DIRS:
        dx, dy = d
        v = g.get((kx + dx, ky + dy), "#")
        if v == ".":
            pos.add(d)
        elif (-dx, -dy) in CS.get(v, ()):
            pos.add(d)
            req.add(d)
    for v, ds in CS.items():
        if req <= ds <= pos:
            ng = g.copy()
            ng[k] = v
            st.append((ng, [(kx + dx, ky + dy) for dx, dy in DIRS]))
