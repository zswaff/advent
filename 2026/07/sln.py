#!/usr/bin/env python3
# -*- coding: utf-8 -*-


from aoc import *

# part 1
ps = pas(["{} is at {i},{i}", "{} is {i},{i} from {}", "{} is between {} and {}"])
d = {e[0]: (i, e[1:]) for i, e in ps}


@cache
def rcv(n):
    i, e = d[n]
    if i == 0:
        return e
    if i == 1:
        dx, dy, nn = e
        nx, ny = rcv(nn)
        return nx + dx, ny + dy
    n1, n2 = e
    x1, y1 = rcv(n1)
    x2, y2 = rcv(n2)
    return (x1 + x2) // 2, (y1 + y2) // 2


r = rcv("SHOVEL")
sm(f"{r[0]},{r[1]}")


# part 2
x_solver = z3.Solver()
y_solver = z3.Solver()
for i, (n, *e) in ps:
    x = z3.Real(f"x_{n}")
    y = z3.Real(f"y_{n}")
    if i == 0:
        x_solver.add(x == e[0])
        y_solver.add(y == e[1])
        continue
    if i == 1:
        dx, dy, nn = e
        x_solver.add(x == z3.Real(f"x_{nn}") + dx)
        y_solver.add(y == z3.Real(f"y_{nn}") + dy)
        continue
    n1, n2 = e
    x_solver.add(2 * x == z3.Real(f"x_{n1}") + z3.Real(f"x_{n2}"))
    y_solver.add(2 * y == z3.Real(f"y_{n1}") + z3.Real(f"y_{n2}"))

if x_solver.check() != z3.sat or y_solver.check() != z3.sat:
    raise RuntimeError("No solution found")
sm(
    f"{x_solver.model().eval(z3.Real("x_X")).as_long()},{y_solver.model().eval(z3.Real("y_X")).as_long()}"
)
