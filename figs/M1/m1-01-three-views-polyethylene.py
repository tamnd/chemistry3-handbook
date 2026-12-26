"""M1, Chapter 1, fig:btl-three-views. A bag, a piece of one chain with its atoms, and the formula."""

import math

from _m1_01 import PE, bag, bracketed, page, panel, words

from chb.figlib import FULL, elements, figure

STEP, RISE = 0.44, 0.27


@figure("m1-01-three-views-polyethylene", size=(FULL, 2.1), kind="three-views",
        alt="Three panels. What you see: a bag with two handles. The particles: a zigzag of eight carbon atoms with two hydrogen atoms on each, and dots at both ends. The symbols: two CH2 groups between brackets with the letter n.")
def views(c):
    page(c, FULL, 2.1)
    for x0, x1, t in ((0.05, 3.55, "what you see"), (3.75, 8.95, "the particles"), (9.15, 13.4, "the symbols")):
        panel(c, x0, 0.1, x1, 4.55, k=0.97)
        words(c, (x0 + x1) / 2, 4.95, t)
    bag(c, 1.8, 0.75, 1.55)
    x, y = 6.35 - 3.5 * STEP, 2.3
    at = [(x + k * STEP, y + (RISE if k % 2 else -RISE) / 2) for k in range(8)]
    ends = [(at[0][0] - STEP * 0.8, at[0][1] + RISE * 0.8), (at[-1][0] + STEP * 0.8, at[-1][1] - RISE * 0.8)]
    c.path([ends[0], *at, ends[1]], color="ink", width=1.6)
    for k, (u, v) in enumerate(at):
        way = 1 if k % 2 else -1
        for s in (-1, 1):
            h = (u + 0.17 * s, v + way * 0.42)
            c.segment((u, v), h, color="ink", width=1.0)
            elements.atom(c, h, "H", 0.12, "none")
        elements.atom(c, (u, v), "C", 0.19, "none")
    for side, (u, v) in zip((-1, 1), ends, strict=True):
        for k in range(3):
            c.circle((u + side * 0.11 * (k + 1), v), 0.03, n=12, fill="ink", color=None)
    elements.atom(c, (5.1, 0.6), "C", 0.17, "none")
    words(c, 5.4, 0.6, "carbon", pos="right")
    elements.atom(c, (7.0, 0.6), "H", 0.12, "none")
    words(c, 7.25, 0.6, "hydrogen", pos="right")
    bracketed(c, PE, 11.2, 2.35, bond=1.05, letters="all", pad=0.45)
    assert math.isclose(sum(p[0] for p in at) / 8, 6.35)
