"""S13, Chapter 2, fig:foi-expected. The way of an alpha particle through a row of atoms whose plus is spread out. The bends
are drawn much too large: one gold atom of this kind turns the particle by 0.007 degrees at the most (P1, Chapter 4)."""

import math

from _s13 import ELECTRON, PROTON, page
from _s13_02 import WAY, alpha

from chb.figlib import BACK, FULL, figure, tint


@figure("s13-02-what-they-expected", size=(FULL, 1.25), kind="drawing",
        alt="A row of five atoms. In each the plus is spread out as a pale red ball with small blue electrons in it. An alpha "
            "particle crosses all five on a path that is almost straight, with small bends up and down.")
def expected(c):
    page(c, FULL, 1.25)
    y, r = 1.6, 1.0
    for k in range(5):
        x = 2.6 + 2.0 * k
        c.circle((x, y), r, fill=tint(PROTON, 0.8), color=tint(PROTON, 0.3), width=0.6, layer=BACK)
        for j in range(9):
            a, q = math.radians(40 * j + 25 * k), 0.8 if j % 3 else 0.42
            c.circle((x + q * math.cos(a), y + q * math.sin(a)), 0.05, fill=ELECTRON, color=None)
    alpha(c, 0.45, y, 0.13)
    c.path([(0.65, y), (1.7, y), (3.6, y + 0.07), (5.6, y - 0.02), (7.6, y + 0.12), (9.6, y + 0.08), (11.6, y + 0.2), (12.9, y + 0.25)],
           color=WAY, width=1.4, smooth=True, arrow="->")
    c.text((6.6, 0.55), "plus spread over the whole atom, electrons in it", pos="below", gap=1)
