#!/usr/bin/env python3
# -*- coding: utf-8 -*-


from aoc import *

# part 1
sm(prod(int(e) for e, _ in Counter(ls).most_common(3)))


# part 2
sm(prod(int(e) for e, _ in Counter(ls).most_common()[-3:]))
