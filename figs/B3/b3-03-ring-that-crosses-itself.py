"""B3, Chapter 3, fig:pkg-paper-rings. Three rings of paper with a red and a blue edge, whose end was turned round 0, 1 and 2 times. The first one stands, the others lie flat."""

import math

from _b3 import page, tint
from _b3_01 import words
from _b3_03 import BLUE, PAPER, RED, band, coil, crossings
from chb.figlib import FULL, figure


def fence(c, x, y, a, b, high):
    """A ring of paper that stands on its edge, seen a little from above."""
    for far in (True, False):
        t = [math.pi * k / 40 + (0 if far else math.pi) for k in range(41)]
        low = [(x + a * math.cos(u), y + b * math.sin(u) - high / 2) for u in t]
        top = [(p, q + high) for p, q in low]
        c.polygon([*low, *top[::-1]], fill=tint(PAPER, 0.0) if not far else "#EFE3BC", color=None)
        c.path(top, color=RED, width=1.5)
        c.path(low, color=BLUE, width=1.5)


@figure("b3-03-ring-that-crosses-itself", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Three rings of paper with one red and one blue edge. The first stands like a round fence. The second lies as an eight and passes over itself once. The third lies as a chain of three loops and passes over itself twice.")
def rings(c):
    page(c, FULL, 1.75)
    fence(c, 2.15, 2.6, 1.55, 0.55, 0.65)
    for k, x, long, high in ((1, 6.4, 1.75, 0.95), (2, 11.1, 2.15, 0.95)):
        pts = coil(k, long, high)
        if len(crossings([pts])) != k:
            raise ValueError("the ring passes over itself at a wrong number of places")
        band(c, pts, lambda p, x=x: (x + p[0], 2.6 + p[1]), 0.4 if k == 1 else 0.34)
    for x, a, b in ((2.15, "no turn", "it stands"), (6.4, "one turn", "over itself once"), (11.1, "two turns", "over itself twice")):
        words(c, x, 0.85, a)
        words(c, x, 0.4, b, colour="mutedtext")
