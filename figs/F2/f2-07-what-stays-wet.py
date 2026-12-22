"""F2, Chapter 7, fig:cry-what-stays-wet. Grains of sand on paper from near: a film round each and solution in the corners."""

import math

from _f2_07 import DEEP, PAPER, SAND, WATER, pointer, tint

from chb.figlib import WIDE, figure

R = 1.0
GRAINS = [(R * (2.02 * i + (1.01 if j % 2 else 0)), 1.35 + 1.76 * j, R * s) for j, row in enumerate(((1, 0.94, 1, 0.97, 1, 0.95), (0.96, 1, 0.93, 1, 0.98), (1, 0.95, 1, 0.97)))
          for i, s in enumerate(row)]
GRAINS = [(x + (2.02 if k > 10 else 0), y, r) for k, (x, y, r) in enumerate(GRAINS)]


@figure("f2-07-what-stays-wet", size=(WIDE, 2.4), kind="drawing",
        alt="Three rows of round grains of sand on a layer of paper, from near. Each grain has a thin film of liquid, and in the narrow corners where two grains touch the liquid is thick. "
            "In the middle between the grains there is air. The paper is full of liquid.")
def wet(c):
    c.view(-5.6, 16.2, -1.3, 7.2)
    c.path([(-1.6, -0.75), (11.8, -0.75), (11.8, 0.3), (-1.6, 0.3)], closed=True, color=None, fill=DEEP)
    for k in range(4):
        y = -0.6 + 0.27 * k
        c.path([(-1.6 + 1.34 * i, y + (0.1 if (i + k) % 2 else -0.05)) for i in range(11)], color=PAPER, width=1.6, smooth=True)
    for i, (x, y, r) in enumerate(GRAINS):
        for u, v, s in GRAINS[i + 1:]:
            if math.dist((x, y), (u, v)) < r + s + 0.15:
                c.segment((x, y), (u, v), color=DEEP, width=9.0)
        if y < 2:
            c.segment((x, y - 0.6), (x, 0.2), color=DEEP, width=13.0)
        c.circle((x, y), r + 0.11, fill=DEEP, color=None)
    for x, y, r in GRAINS:
        c.circle((x, y), r - 0.05, fill=tint(SAND, 0.45), color=SAND, width=0.9)
    x, y, r = GRAINS[11]
    pointer(c, "a grain of sand", (0.3, 5.6), (x - 0.4, y + 0.2), "left")
    pointer(c, "salt solution", (11.6, 5.4), (GRAINS[14][0] + 0.02, 3.98), "right", WATER)
    pointer(c, "air", (11.9, 2.5), (9.09, 1.95), "right")
    pointer(c, "paper", (12.4, -0.2), (11.8, -0.2), "right")
