"""B1, Chapter 11, fig:lip-ball-sheet. A small ball and a piece of a sheet, cut open, on one scale."""

import numpy as np
from _b1 import page
from _b1_11 import GREY, SEA, TAIL, heading, lipid, polar, ruler, say, sheet, tint, upright
from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 2.75
NM = 0.98                                                 # centimetres for one nanometre
R = 1.67 * NM                                             # the oil of the ball is as deep as a stretched tail with 12 carbon atoms
HALF = 1.41 * NM                                          # half of the oil of the sheet: 0.916 nm³ over 0.65 nm²


@figure("b1-11-ball-and-sheet-cut", size=(FULL, H), kind="drawing",
        alt="Left: a small ball cut open, with fourteen heads around it and tails that fill the middle, 3.3 nanometres of oil across. Right on the same scale: a piece of a sheet with two layers of heads and 2.8 nanometres of oil between them. A bar of 1 nanometre. Water is around both.")
def f(c):
    page(c, FULL, H)
    c.polygon([(0.1, 0.95), (13.36, 0.95), (13.36, 6.15), (0.1, 6.15)], color=None, fill=SEA, layer=FILL)
    heading(c, 2.75, 6.6, "a ball, 56 molecules")
    heading(c, 9.5, 6.6, "a piece of a sheet")
    o, h = np.array((2.75, 3.55)), 0.27
    c.circle(o, R, color=None, fill=tint(TAIL, 0.86))
    for k in range(14):
        a = 360 * k / 14 + 5
        lipid(c, o + polar(a, R + h), a + 180, 1, (R + h) * (0.97 if k % 2 else 0.8), h, seed=k + 2, soft=0.07, width=1.5)
    y, x0, x1 = 3.55, 6.45, 12.35
    c.polygon([(x0 - 0.4, y - HALF - h), (x1 + 0.4, y - HALF - h), (x1 + 0.4, y + HALF + h), (x0 - 0.4, y + HALF + h)], color=None, fill=tint(TAIL, 0.86))
    sheet(c, x0, x1, y, half=HALF + h, step=0.806 * NM, r=h, soft=0.09, width=1.5, jitter=0.04)
    upright(c, 5.55, y - HALF, 2 * HALF, "", "left")
    say(c, 5.5, y + HALF + 0.55, "2.8 nm", "ink")
    ruler(c, 0.35, 0.45, NM, "", True)
    say(c, 0.35 + NM + 0.15, 0.45, "1 nm", "ink", "right")
    say(c, 13.3, 0.45, "water all around", GREY, "left")
