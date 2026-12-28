"""B3, Chapter 8, fig:cdn-opening. A line of signs that nobody can read goes into a machine, and beads come out."""

import math

from _b3 import EDGE, GREY, page, tint
from _b3_01 import lines, panel, words
from chb.figlib import FULL, figure

LINE = "abcadbbacdabdcca"
INKS = ("#B45309", "#4D7C0F", "#1D4ED8", "#BE123C", "#6B7280")


def sign(c, x, y, kind, r=0.17):
    """Four signs that belong to no language."""
    if kind == "a":
        c.circle((x, y), r, color="ink", width=1.4)
    elif kind == "b":
        c.path([(x - r, y - r), (x, y + r), (x + r, y - r)], color="ink", width=1.4)
    elif kind == "c":
        c.segment((x, y - r), (x, y + r), color="ink", width=1.4)
        c.segment((x - r, y), (x + r, y), color="ink", width=1.4)
    else:
        c.path([(x + r * (k / 10 - 1), y + 0.6 * r * math.sin(math.pi * k / 5)) for k in range(21)], color="ink", width=1.4)


@figure("b3-08-opening-strange-book", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="An open book at the left with rows of four kinds of signs. One row goes along an arrow into a box, and a chain of five coloured beads comes out at the right.")
def opening(c):
    page(c, FULL, 2.0)
    for x0, x1, n in ((0.2, 2.5, 0), (2.5, 4.8, 7)):
        panel(c, x0, 0.9, x1, 4.4, EDGE, 0.98)
        for i in range(5):
            for j in range(4):
                sign(c, x0 + 0.4 + 0.5 * j, 3.95 - 0.62 * i, LINE[(3 * i + j + n) % 16], 0.13)
    words(c, 2.5, 0.5, "a book without a dictionary")
    c.rounded_rect(0.38, 2.42, 4.62, 2.98, 0.1, color="#BE123C", width=1.4)
    c.arrow((4.75, 2.7), (5.6, 2.7), color="ink", width=1.2)
    c.rounded_rect(5.7, 1.5, 8.3, 3.9, 0.25, fill=tint(GREY, 0.85), color=EDGE, width=1.6)
    lines(c, 7.0, 2.92, ("the", "machine"))
    c.arrow((8.4, 2.7), (9.25, 2.7), color="ink", width=1.2)
    xs = [9.7 + 0.78 * k for k in range(5)]
    c.segment((xs[0], 2.7), (xs[-1], 2.7), color=EDGE, width=1.6)
    for u, k in zip(xs, (0, 2, 0, 1, 3), strict=True):
        c.circle((u, 2.7), 0.3, fill=tint(INKS[k], 0.45), color=INKS[k], width=1.2)
    words(c, 11.25, 0.5, "what it builds from your line")
