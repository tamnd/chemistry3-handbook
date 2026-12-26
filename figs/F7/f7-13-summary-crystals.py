"""F7, Chapter 13, fig:wlp-summary. From one step to the 230 names, and the way that leaves the road."""

import numpy as np
from _f7_13 import CELL, STEP, TILE_A, TILE_B, TURN, WRONG, cut, dots, mark, page, penrose, rect

from chb.figlib import FULL, figure


@figure("f7-13-summary-crystals", size=(FULL, 3.0), kind="drawing",
        alt="A road in three stations from left to right: a lattice with two steps; the five orders 1, 2, 3, 4 and 6; and the three numbers 17, 32 and 230. Below it a second way: no step, a floor of two rhombs, sharp points in rings of ten.")
def f(c):
    page(c, FULL, 3.0)
    for k, (x0, x1) in enumerate(((0.12, 4.1), (4.95, 8.6), (9.45, 13.35))):
        c.rounded_rect(x0, 3.75, x1, 7.45, 0.15, color="light", fill="#F8FAFC", width=1.0)
        if k:
            c.arrow((x0 - 0.75, 5.6), (x0 - 0.1, 5.6), width=1.6)
    B = 0.85 * np.array(CELL["oblique"]).T
    dots(c, B, (0.35, 4.5, 3.9, 7.2), (1.25, 5.1))
    for v in B.T:
        c.arrow((1.25, 5.1), (1.25 + v[0], 5.1 + v[1]), color=STEP, width=2.2)
    c.text((2.1, 4.1), "a step that repeats", size="small")
    c.text((5.75, 6.6), "1")
    for n, x, y in ((2, 6.78, 6.6), (3, 7.8, 6.6), (4, 6.25, 5.35), (6, 7.3, 5.35)):
        mark(c, (x, y), n, r=0.24)
        c.text((x, y - 0.5), str(n), size="small")
    c.text((6.77, 4.1), "five orders", size="small")
    for y, number, words in ((6.75, "17", "on a plane"), (5.75, "32", "classes"), (4.75, "230", "in space")):
        c.text((10.15, y), number, color=TURN)
        c.text((10.75, y), words, size="small", pos="right")
    c.text((11.4, 4.1), "lists of names", size="small")
    c.path([(2.1, 3.65), (2.1, 1.75), (4.7, 1.75)], color=WRONG, width=1.4, dash="dashed")
    c.arrow((4.7, 1.75), (4.9, 1.75), color=WRONG, width=1.4)
    c.text((2.25, 2.2), "order, no step", size="small", color=WRONG, pos="right")
    box = (4.95, 0.3, 8.6, 3.2)
    for thick, pts in penrose(5)[0]:
        got = cut([(6.5 + 0.5 * x, 1.6 + 0.5 * y) for x, y in pts], box)
        if len(got) > 2:
            c.path(got, closed=True, color="ink", fill=TILE_A if thick else TILE_B, width=0.5)
    c.path(rect(*box), closed=True, color="ink", width=0.9)
    c.arrow((8.7, 1.75), (9.35, 1.75), width=1.6)
    c.rounded_rect(9.45, 0.3, 13.35, 3.2, 0.12, color=None, fill="#0B1320")
    for r, start, size in ((0.0, 0, 0.12), (0.62, 18, 0.05), (1.0, 0, 0.09), (1.22, 18, 0.05)):
        for i in range(10 if r else 1):
            w = np.radians(start + 36 * i)
            c.circle((11.4 + r * np.cos(w), 1.75 + r * np.sin(w)), size, color=None, fill="#FDE68A")
