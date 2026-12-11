#!/usr/bin/env python3
# -*- coding: utf-8 -*-


from aoc import *

# part 1
r = re.compile(r"(.*) (if.*)")
acc = 2026
exec(r.sub(r"\2:\n    \1", dt))
sm(acc)

# part 2
s = [(2026, 2026)]
for e, (v, *sim) in reversed(
    pas(
        [
            "acc = acc + {i}",
            "acc = acc + {i} if acc {} {i}",
            "acc = {i} - acc",
            "acc = {i} - acc if acc {} {i}",
        ]
    )
):
    ia = e <= 1
    op, lm = sim or (None, None)
    ns = []
    for lo, hi in s:
        nlo, nhi = (lo - v, hi - v) if ia else (v - hi, v - lo)
        if op == ">":
            ns.append((lo, min(hi, lm)))
            nlo = max(nlo, lm + 1)
        elif op == "<":
            ns.append((max(lo, lm), hi))
            nhi = min(nhi, lm - 1)
        ns.append((nlo, nhi))

    s = []
    for lo, hi in sorted(ns):
        if lo > hi:
            continue
        if s and lo <= s[-1][1] + 1:
            s[-1] = (s[-1][0], max(s[-1][1], hi))
        else:
            s.append((lo, hi))

sm(sum(hi - lo + 1 for lo, hi in s))
