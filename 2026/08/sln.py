#!/usr/bin/env python3
# -*- coding: utf-8 -*-


from aoc import *

# part 1
sd, pws, pwl = [e.split()[-1] for e in ls]
pws, pwl = int(pws), int(pwl)
c = sd
for i in count():
    if len(c) >= pws + pwl:
        break
    c += c[i : i * 2 + 1][::-1]
sm(c[pws - 1 : pws + pwl - 1])


# part 2
lsd = len(sd)


@cache
def rcv(n):
    if n <= lsd:
        return sd[n - 1]
    k = (1 + isqrt(8 * (n - lsd) - 7)) // 2
    end = lsd + k * (k + 1) // 2
    return rcv(k + (end - n))


npws = pws + 100000000000000
sm("".join(rcv(i) for i in range(npws, npws + pwl)))
