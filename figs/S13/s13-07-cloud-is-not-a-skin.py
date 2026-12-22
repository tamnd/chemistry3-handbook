"""S13, Chapter 7, fig:roo-cloud-is-not-a-skin. A cloud has no edge: the lines that hold 90 and 99 of 100 looks."""

import math

from _s13 import page
from _s13_07 import field, holds, looks, ruler, speckle, spot

from chb.figlib import FULL, figure

DOTS = [(y, z) for _, y, z in looks(2000, 55)]


@figure("s13-07-cloud-is-not-a-skin", size=(FULL, 2.55), kind="drawing",
        alt="A round cloud of blue dots with two dashed circles. The inner circle has a radius of 0.14 nanometres and holds 90 of 100 "
            "looks. The outer one has a radius of 0.22 nanometres and holds 99 of 100 looks. Some dots lie outside both.")
def no_edge(c):
    page(c, FULL, 2.55)
    x, y, s = 3.3, 3.25, 10.6
    field(c, 0.1, 0.1, 6.4, 6.3)
    speckle(c, ((x + s * a, y + s * b) for a, b in DOTS if max(abs(a), abs(b)) < 0.285), size=1.0)
    spot(c, x, y, 0.07)
    ruler(c, 5.65, 0.8, s, 0.1)
    for part, up, words in ((0.9, 25, "holds 90 of 100 looks"), (0.99, 50, "holds 99 of 100 looks")):
        r = s * holds(part)
        c.circle((x, y), r, color="ink", width=1.1, dash="dashed", layer=3)
        a = math.radians(up)
        p = (x + r * math.cos(a), y + r * math.sin(a))
        q = (7.0, p[1] + (0.1 if up == 25 else 0.3))
        c.segment(p, q, color="ink", width=0.6, layer=3)
        c.text(q, words, pos="right", gap=3)
    c.text((7.0, 2.6), "Both lines are drawn by us.", pos="right", gap=3)
    c.text((7.0, 1.95), "The atom has no such line.", pos="right", gap=3)
