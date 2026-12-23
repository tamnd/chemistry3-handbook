"""A2, Chapter 6, fig:cnm-turning. Left: (propan-2-yl)benzene with the mirror that joins its two CH3. Right: a C(CH3)3 group seen along the bond that holds it."""

import math

from _a2 import page
from _a2_06 import carbon_kinds, disc, draw, lines, mark

from chb.figlib import FULL, figure

H = 2.35


@figure("a2-06-turning-group", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left: a benzene ring with a CH(CH3)2 group and a dashed mirror line along the molecule. The two methyl groups above and below the line have the same letter a. "
            "Right: three methyl groups around one carbon, a third of a circle apart, all with the letter a, and a curved arrow from each to the next.")
def turning(c):
    page(c, FULL, H)
    x, y = 3.2, 3.55
    d = draw(c, "cumene", x, y, 1.05, 30)
    kinds = carbon_kinds(d.mol)
    assert len(kinds) == 6 and kinds[0] == [0, 2]
    c.segment((x - 2.9, y), (x + 2.9, y), color="muted", width=0.9, dash="dashed")
    mark(c, d, kinds, 0.21)
    lines(c, x, 0.85, ("two CH$_3$ on one CH:", "the mirror joins them"))
    u, v = 10.1, 3.55
    for k in range(3):
        a = math.radians(90 + 120 * k)
        c.segment((u, v), (u + 1.35 * math.cos(a), v + 1.35 * math.sin(a)), width=1.4)
        disc(c, u + 1.35 * math.cos(a), v + 1.35 * math.sin(a), 0, 0.24)
        g = math.degrees(a)
        way = [(u + 1.75 * math.cos(math.radians(t)), v + 1.75 * math.sin(math.radians(t))) for t in range(int(g) + 18, int(g) + 103, 4)]
        c.path(way, color="muted", width=1.0, arrow="->")
    c.circle((u, v), 0.2, width=1.2, fill="white")
    lines(c, u, 0.85, ("three CH$_3$ on one C, seen along the bond", "to the ring: a turn joins them"))
