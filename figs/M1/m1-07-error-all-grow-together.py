"""M1, Chapter 7: error all grow together."""

import math
import random

from _m1_07 import GREY, ONE, cross, hook, page, words

from chb.figlib import FULL, figure


H = 2.2


@figure("m1-07-error-all-grow-together", size=(FULL, H), aspect="auto", kind="particles",
        alt="Two boxes with the same number of units. Left, crossed out: many short pieces of three units and no single units. Right, with a hook: three long chains among many single units.")
def together(c):
    page(c, FULL, H)
    dice = random.Random(3)
    for x0, title in ((0.3, "all grow together"), (7.2, "one after the other")):
        c.rounded_rect(x0, 0.35, x0 + 6.0, 4.4, 0.12, color="ink", width=1.0)
        words(c, x0 + 3.0, 4.85, title)
    for i in range(9):
        for j in range(8):
            x, y = 0.72 + 0.62 * i, 0.65 + 0.49 * j
            a = dice.uniform(-0.5, 0.5)
            q = [(x + 0.17 * k * math.cos(a), y + 0.17 * k * math.sin(a)) for k in range(3)]
            c.path(q, color=ONE, width=1.4)
            for p in q:
                c.circle(p, 0.06, n=16, fill=ONE, color=ONE, width=0.4)
    grid = {(i, j): (7.42 + 0.31 * i, 0.58 + 0.33 * j) for i in range(19) for j in range(12)}
    used = set()
    for start, way_ in (((1, 9), "rrrdrrurrrdrr"), ((9, 6), "rrdrrrurrdr"), ((2, 2), "rrurrrdrrrurr")):
        path = [start]
        for d in way_:
            a, b = path[-1]
            path.append((a + (d == "r"), b + (d == "u") - (d == "d")))
        used |= set(path)
        c.path([grid[p] for p in path], color=ONE, width=1.6)
    for p, q in grid.items():
        if p in used:
            c.circle(q, 0.075, n=16, fill=ONE, color=ONE, width=0.4)
        else:
            c.circle(q, 0.055, n=14, fill="white", color=GREY, width=0.7)
    cross(c, 5.95, 4.85)
    hook(c, 12.85, 4.85)
