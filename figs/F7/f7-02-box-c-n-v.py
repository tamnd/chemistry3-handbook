"""F7, Chapter 2, fig:knd-c-n-v. Water, ammonia and bromine pentafluoride with their mirrors along the axis."""

import math

import numpy as np
from _f7 import MIRROR, page
from _f7_02 import box_name, read, show

from chb.figlib import FULL, figure


@figure("f7-02-box-c-n-v", size=(FULL, 2.6), kind="molecule-3d",
        alt="Water, ammonia and bromine pentafluoride, each with an upright blue axis and with orange planes that contain it. Water has two planes, ammonia three and bromine pentafluoride four.")
def three(c):
    page(c, FULL, 2.6)
    row = [("water", "C2v", read("water"), 2, (34, 24), 1.2, 1.35, 1.2), ("ammonia", "C3v", read("ammonia"), 3, (78, 26), 1.15, 1.35, 1.2),
           ("bromine-pentafluoride", "C4v", read("bromine-pentafluoride", (0, -1, 0)), 4, (30, 28), 0.62, 2.7, 2.3)]
    for k, (words, name, model, n, view, scale, half, side) in enumerate(row):
        x = 2.2 + 4.52 * k
        first = model[1][-1] if n != 4 else next(p for p in model[1][1:] if abs(p[1]) < 0.5)
        start = math.atan2(first[2], first[0])
        planes = [("p", (-math.sin(start + math.pi * j / n), 0, math.cos(start + math.pi * j / n)), side) for j in range(n)]
        for _, normal, _ in planes:                                               # each plane is a mirror of the places
            u = np.array(normal)
            there = model[1] - 2 * np.outer(model[1] @ u, u)
            assert all(min(np.linalg.norm(model[1] - p, axis=1)) < 0.03 for p in there), words
        show(c, model, (*view, scale, (x, 3.2)), [("a", (0, 1, 0), n, half), *planes])
        c.text((x - 0.9, 0.4), f"{n} mirrors", size="footnotesize", color=MIRROR)
        c.label((x + 1.0, 0.4), box_name(name), pos="center")
        if k:
            c.segment((x - 2.26, 0.2), (x - 2.26, 6.3), color="light", width=0.7)
