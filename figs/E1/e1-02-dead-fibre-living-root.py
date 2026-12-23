"""E1, Chapter 2, fig:hai-dead. The root of a hair in its pocket in the skin, and the fibre above it."""

from _e1 import page
from _e1_02 import FILL, HAIR, INSIDE, STRUT, tint

from chb.figlib import FULL, figure

LIVING, DEAD = "#BE123C", "#4B5563"


@figure("e1-02-dead-fibre-living-root", size=(FULL, 3.1), kind="drawing",
        alt="Skin cut open. A pocket goes down into it. At its bottom sits a round bulb of living cells in red. Above it the cells become long and pale, and "
            "from the surface of the skin upwards stands a finished hair with scales, marked as dead.")
def dead_fibre(c):
    page(c, FULL, 3.1)
    x, skin = 4.6, 4.7
    c.path([(0.2, 0.2), (0.2, skin), (x - 0.75, skin), (x - 0.62, skin - 0.5), (x - 0.62, 2.0), (x - 1.0, 1.2), (x - 0.7, 0.55), (x, 0.4), (x + 0.7, 0.55), (x + 1.0, 1.2),
            (x + 0.62, 2.0), (x + 0.62, skin - 0.5), (x + 0.75, skin), (6.1, skin), (6.1, 0.2)], closed=True, color=None, fill="#F6E1D3", layer=FILL)
    for s in (1, -1):
        c.path([(x + s * 4.4 if s < 0 else 6.1, skin), (x + s * 0.75, skin), (x + s * 0.62, skin - 0.5), (x + s * 0.62, 2.0), (x + s * 1.0, 1.2), (x + s * 0.7, 0.55), (x, 0.4)], color="ink", width=1.1)
    c.path([(x - 0.33, 7.6), (x - 0.33, 2.3), (x - 0.72, 1.3), (x - 0.5, 0.78), (x, 0.62), (x + 0.5, 0.78), (x + 0.72, 1.3), (x + 0.33, 2.3), (x + 0.33, 7.6)], color=HAIR, width=1.2, fill=INSIDE, layer=FILL)
    for i, y in enumerate((0.92, 1.18, 1.44, 1.7)):                                      # living cells: round, with a nucleus
        half = (0.34, 0.5, 0.48, 0.38)[i]
        n = (3, 4, 4, 3)[i]
        for k in range(n):
            p = (x - half + 2 * half * k / (n - 1), y)
            c.circle(p, 0.125, color=LIVING, width=0.8, fill=tint(LIVING, 0.75))
            c.circle(p, 0.035, color=None, fill=LIVING)
    for i in range(4):                                                                  # the cells grow long and lose their nucleus
        y = 2.15 + 0.52 * i
        for k in range(2):
            a, h = x - 0.13 + 0.26 * k, 0.17 + 0.03 * i
            c.path([(a, y - h), (a + 0.09, y), (a, y + h), (a - 0.09, y)], closed=True, color=HAIR, width=0.6, fill=tint(LIVING, 0.82 + 0.04 * i) if i < 3 else INSIDE)
    for k in range(6):                                                                  # scales with their free edges to the end, upwards
        y = 4.75 + 0.48 * k
        for s in (1, -1):
            c.path([(x + s * 0.33, y - 0.42), (x + s * 0.42, y), (x + s * 0.33, y)], color=HAIR, width=0.9)
        c.path([(x - 0.42, y), (x - 0.2, y + 0.12), (x, y + 0.15), (x + 0.2, y + 0.12), (x + 0.42, y)], color=HAIR, width=0.6)
    u = 6.4
    for y0, y1, colour, words in ((4.8, 7.6, DEAD, ("the fibre:", "dead, finished, a thread")), (2.0, 4.6, "#B45309", ("on the way up:", "cells fill with keratin and die")), (0.55, 1.85, LIVING, ("the root:", "living cells divide"))):
        c.segment((u, y0), (u, y1), color=colour, width=2.4)
        m = (y0 + y1) / 2
        c.text((u + 0.25, m + 0.23), STRUT + words[0], pos="right", gap=0, color=colour)
        c.text((u + 0.25, m - 0.23), STRUT + words[1], pos="right", gap=0)
    c.text((0.4, skin - 0.35), STRUT + "skin", pos="right", gap=0)
    c.text((0.4, skin + 0.4), STRUT + "air", pos="right", gap=0, color="mutedtext")
