"""S14, Chapter 12, fig:des-foam-before-and-after. The same ball stopped by a hard floor and by a thick layer of foam."""

import math

from _s14_12 import FILL, MARK, page, tint

from chb.figlib import FULL, figure

FOAM, PUSH = "#B45309", "#B3471B"
HARD, SOFT = 2.0, 20.0                                             # mm, the way on which the ball stops
LONG = 2.5                                                         # cm on the page for the push of the hard floor
SCALE = 0.05                                                       # cm on the page for one mm
assert math.isclose(HARD / SOFT, 0.1)                              # the mean push is m v^2 / (2 way), so ten times the way gives a tenth


def cells(c, x0, y0, wide, high, rows, n, fold=0.0):
    """Foam: rows of cells with thin walls. fold bends the upright walls."""
    h, w = high / rows, wide / n
    c.path([(x0, y0), (x0 + wide, y0), (x0 + wide, y0 + high), (x0, y0 + high)], closed=True, color=None, fill=tint(FOAM, 0.86), layer=FILL)
    for i in range(rows + 1):
        c.segment((x0, y0 + h * i), (x0 + wide, y0 + h * i), color=FOAM, width=1.0)
    for i in range(rows):
        for j in range(n + 1):
            x = min(max(x0 + w * (j + 0.5 * (i % 2)), x0), x0 + wide)
            s = fold * (1 if (i + j) % 2 else -1)
            c.path([(x, y0 + h * i), (x + s, y0 + h * (i + 0.33)), (x - s, y0 + h * (i + 0.67)), (x, y0 + h * (i + 1))], color=FOAM, width=1.0)


@figure("s14-12-foam-before-and-after", size=(FULL, 2.45), kind="drawing",
        alt="Three drawings of one heavy ball. Left, it hits a hard floor and stops on a way of 2 mm, with a long arrow for the push. In the middle it touches a thick layer of foam with whole "
            "cells. Right, the cells under it are folded flat, the way was 20 mm, and the arrow for the push is ten times shorter.")
def foam(c):
    page(c, FULL, 2.45)
    y0, r, thick = 1.2, 0.62, 1.55
    for k, x in enumerate((2.1, 6.75, 11.3)):
        c.path([(x - 1.9, y0 - 0.28), (x + 1.9, y0 - 0.28), (x + 1.9, y0), (x - 1.9, y0)], closed=True, color=None, fill="#9CA3AF", layer=FILL)
        c.segment((x - 1.9, y0), (x + 1.9, y0), color="ink", width=1.4)
        if k == 0:
            base = y0
        elif k == 1:
            cells(c, x - 1.6, y0, 3.2, thick, 5, 8)
            base = y0 + thick
        else:
            down = SOFT * SCALE
            cells(c, x - 1.6, y0, 0.8, thick, 5, 2)
            cells(c, x + 0.8, y0, 0.8, thick, 5, 2)
            cells(c, x - 0.8, y0, 1.6, thick - down, 5, 4, fold=0.09)
            base = y0 + thick - down
            c.arrow((x + 1.75, y0 + thick), (x + 1.75, base), color=MARK, width=1.2)
            c.segment((x + 0.7, base), (x + 1.85, base), color=MARK, width=0.7, dash="dashed")
        c.circle((x, base + r), r, color="ink", width=1.0, fill="#D1D5DB")
        if k != 1:
            size = LONG * (1.0 if k == 0 else HARD / SOFT)
            c.arrow((x, base + 0.1 + (0 if k == 0 else 0.35)), (x, base + 0.1 + (0 if k == 0 else 0.35) + size), color=PUSH, width=3.0)
        c.text((x, 0.42), r"\strut " + ("hard floor: way 2 mm", "foam, before", "foam, after: way 20 mm")[k], pos="center")
    c.text((2.35, 3.7), r"\strut push", pos="right", color=PUSH)
    c.text((11.3, 3.3), r"\strut push", pos="center", color=PUSH, size="small")
