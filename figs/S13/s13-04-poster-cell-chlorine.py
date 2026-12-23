"""S13, Chapter 4, fig:iso-poster-cell-chlorine. The opening: one field of the wall table, and beside it a bag with two kinds of bean."""

import math

from _s13 import page, tile
from _s13_04 import HEAVY, LIGHT, WALL
from _s13_tags import part

from chb.figlib import FULL, figure, tint

assert WALL["Cl"] == "35.45"


@figure("s13-04-poster-cell-chlorine", size=(FULL, 2.4), kind="drawing",
        alt="On the left one large field of the wall table: the symbol Cl, over it the number 17, which is the proton number, and under it "
            "the number 35.45 with a question mark. On the right an open paper bag with small green beans and some larger brown ones.")
def field(c):
    page(c, FULL, 2.4)
    c.rounded_rect(1.0, 0.6, 4.4, 5.5, 0.12, color="#B45309", width=1.4, fill=tint("#B45309", 0.88))
    c.label((2.7, 3.15), r"\mathrm{Cl}", pos="center", size="LARGE")
    c.label((2.7, 4.7), "17", pos="center", size="large", tick=True)
    c.label((2.7, 1.45), "35.45", pos="center", size="large", tick=True)
    part(c, (3.05, 4.7), "the proton number", (4.9, 4.95))
    part(c, (3.35, 1.45), "and this?", (4.9, 1.2), colour="#BE123C")
    x0, x1, y0, y1 = 8.9, 12.6, 0.6, 4.1
    c.polygon([(x0, y0), (x1, y0), (x1 + 0.15, y1), (x1 - 0.5, y1 + 0.3), (x1 - 1.1, y1), (x1 - 1.8, y1 + 0.3), (x1 - 2.5, y1),
               (x1 - 3.1, y1 + 0.3), (x0 - 0.15, y1)], color="ink", width=1.0, fill=tint("#CA8A04", 0.8))
    c.rounded_rect(x0 + 0.35, y0 + 0.35, x1 - 0.35, y0 + 2.75, 0.2, color="muted", width=0.8, fill="white")
    for k in range(20):
        x, y = x0 + 0.8 + (k % 5) * 0.52, y0 + 0.75 + (k // 5) * 0.53
        big = k in (3, 6, 12, 14, 17)
        a, b = (0.23, 0.17) if big else (0.16, 0.12)
        t = 0.9 * k
        pts = [(x + a * math.cos(u) * math.cos(t) - b * math.sin(u) * math.sin(t), y + a * math.cos(u) * math.sin(t) + b * math.sin(u) * math.cos(t))
               for u in (2 * math.pi * j / 24 for j in range(24))]
        ink = HEAVY if big else LIGHT
        c.path(pts, closed=True, color=ink, width=0.7, fill=tint(ink, 0.35))
    c.text(((x0 + x1) / 2, 5.1), "two kinds in one bag", pos="center")
