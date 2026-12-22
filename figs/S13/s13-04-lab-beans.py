"""S13, Chapter 4, fig:iso-lab-beans. What stands on the table: two heaps, a bag, a pocket scale."""

import math

from _s13 import page
from _s13_04 import HEAVY, LIGHT

from chb.figlib import FULL, figure, tint


def bean(c, x, y, a, t, ink):
    pts = [(x + a * math.cos(u) * math.cos(t) - 0.72 * a * math.sin(u) * math.sin(t), y + a * math.cos(u) * math.sin(t) + 0.72 * a * math.sin(u) * math.cos(t))
           for u in (2 * math.pi * j / 24 for j in range(24))]
    c.path(pts, closed=True, color=ink, width=0.6, fill=tint(ink, 0.35))


@figure("s13-04-lab-beans", size=(FULL, 2.2), kind="drawing",
        alt="A table from the front of the lab: a heap of small beans, a heap of large beans, a small flat scale with some beans in a lid and the display "
            "2.13 g, and an open paper bag for the mixture.")
def table(c):
    page(c, FULL, 2.2)
    for x0, a, ink, n, words in ((0.6, 0.13, LIGHT, 7, "60 small ones"), (3.9, 0.2, HEAVY, 5, "40 large ones")):
        for row in range(4):
            for k in range(n - row):
                bean(c, x0 + a * 1.9 * (k + row / 2) + 0.2, 1.75 + row * a * 1.45, a, 0.7 * (k + 2 * row), ink)
        c.text((x0 + a * 1.9 * n / 2 + 0.1, 0.8), words, pos="center")
    c.rounded_rect(6.9, 1.5, 9.7, 2.05, 0.1, color="ink", width=1.0, fill=tint("ink", 0.8))
    c.path([(7.25, 2.45), (7.25, 2.1), (9.35, 2.1), (9.35, 2.45)], color="ink", width=1.2)
    for k in range(9):
        big = k in (1, 4, 6)
        bean(c, 7.5 + 0.215 * k, 2.27 + (0.05 if big else 0), 0.17 if big else 0.12, 0.8 * k, HEAVY if big else LIGHT)
    c.rounded_rect(7.75, 1.58, 8.85, 1.97, 0.04, color="ink", width=0.6, fill="white")
    c.label((8.3, 1.775), r"2.13\ \mathrm{g}", pos="center", size="footnotesize")
    c.text((8.3, 0.8), "a pocket scale", pos="center")
    c.polygon([(10.8, 1.5), (12.5, 1.5), (12.65, 4.0), (12.1, 4.2), (11.65, 4.0), (11.2, 4.2), (10.65, 4.0)], color="ink", width=1.0, fill=tint("#CA8A04", 0.75))
    c.text((11.65, 0.8), "a paper bag", pos="center")
    c.segment((0.3, 1.45), (13.1, 1.45), color="ink", width=1.2)
