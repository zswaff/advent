#!/usr/bin/env python3
# -*- coding: utf-8 -*-


from aoc import *

# part 1
s = {0}
ops = dt[1:-1].split("] [")
for _ in range(3):
    ns = set(s)
    for x in s:
        for op in ops:
            if op == "bksp":
                if x >= 10:
                    ns.add(int(str(x)[:-1]))
                continue
            if op == "oct":
                ns.add(int(oct(x)[2:]))
                continue
            if "->" in op:
                a, b = op.split("->")
                ns.add(int(str(x).replace(a, b)))
                continue
            if op.startswith("/"):
                ns.add(x // int(op[1:]))
                continue
            if op.startswith("*"):
                ns.add(x * int(op[1:]))
                continue
            ns.add(int(str(x) + op))
    s = ns
sm(sum(s))

# part 2
s = set()
q = [0]
while q:
    x = q.pop()
    if x in s or x >= 10**4:
        continue
    s.add(x)
    for op in ops:
        if op == "bksp":
            if x >= 10:
                q.append(int(str(x)[:-1]))
            continue
        if op == "oct":
            q.append(int(oct(x)[2:]))
            continue
        if "->" in op:
            a, b = op.split("->")
            q.append(int(str(x).replace(a, b)))
            continue
        if op.startswith("/"):
            q.append(x // int(op[1:]))
            continue
        if op.startswith("*"):
            q.append(x * int(op[1:]))
            continue
        q.append(int(str(x) + op))
sm(sum(s))
