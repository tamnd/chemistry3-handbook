"""S13, Chapter 4, fig:iso-sort-balls-by-wind. A light ball and a heavy ball roll through the wind of a fan."""

import math

from _s13 import page
from _s13_04 import HEAVY, LIGHT, atom

from chb.figlib import FULL, figure, tint


def way(x, m):
    """The path from (1.2, 3.9): straight, then a steady push down from x = 4.6 to 8.4, then straight again."""
    a = 0.06 / m
    if x < 4.6:
        return 3.95
    d = min(x, 8.4) - 4.6
    return 3.95 - a * d * d - (2 * a * d * (x - 8.4) if x > 8.4 else 0)


@figure("s13-04-sort-balls-by-wind", size=(FULL, 2.35), kind="drawing",
        alt="Seen from above, two balls of the same size roll from left to right with the same speed. In the middle a fan blows on them from the "
            "side. The light hollow ball is blown far off its way and ends in the lower box. The heavy solid ball is blown off a little and ends in "
            "the upper box.")
def wind(c):
    page(c, FULL, 2.35)
    c.circle((6.5, 5.45), 0.12, color="ink", width=0.8, fill="ink")
    for s in (-1, 1):
        c.path([(6.5 + s * (0.12 + 0.85 * t), 5.45 + 0.13 * math.sin(math.pi * t) * u) for u in (1, -1) for t in ([j / 10 for j in range(11)] if u == 1 else [j / 10 for j in range(10, -1, -1)])],
               closed=True, color="ink", width=0.8, fill=tint("ink", 0.75))
    c.text((7.65, 5.45), "a fan", pos="right", gap=2)
    for x in (4.9, 5.7, 6.5, 7.3, 8.1):
        c.arrow((x, 5.05), (x, 4.35), color="muted", width=1.0)
    for m, ink in ((1.0, LIGHT), (4.2, HEAVY)):
        xs = [1.6 + 0.1 * k for k in range(101)]
        c.path([(x, way(x, m)) for x in xs], color=ink, width=1.3, dash="dashed")
        atom(c, 11.9, way(11.9, m), 0.3, ink)
    atom(c, 1.25, 4.35, 0.3, LIGHT)
    atom(c, 1.25, 3.55, 0.3, HEAVY)
    c.circle((1.25, 3.55), 0.2, color=HEAVY, fill=HEAVY, width=0.5)
    c.circle((11.9, way(11.9, 4.2)), 0.2, color=HEAVY, fill=HEAVY, width=0.5)
    c.text((1.0, 5.0), "hollow", pos="right", gap=0, color=LIGHT)
    c.text((1.0, 2.9), "solid", pos="right", gap=0, color=HEAVY)
    for m in (1.0, 4.2):
        y = way(11.9, m)
        c.path([(11.3, y + 0.5), (12.6, y + 0.5), (12.6, y - 0.5), (11.3, y - 0.5)], color="ink", width=1.2)
    c.text((4.5, 0.9), "the same push, two different ways", pos="center", color="mutedtext")
