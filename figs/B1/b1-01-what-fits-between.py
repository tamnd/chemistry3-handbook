"""B1, Chapter 1, fig:cel-fits. The square of 50 nm for three guests. The shaded part is where the middle of the guest can be: it stays
half a guest away from each molecule. The share is counted on a grid for this drawn square."""

import math

import numpy as np
from _b1 import PROTEIN, STRUT, page
from _b1_01 import ACROSS, RIBOSOME, SIDE, ball, bar, frame, ribosome, square_50

from chb.figlib import FULL, figure
from chb.figlib.tikz import BACK, FILL

S = 4.2 / SIDE
FREE = "#F4C95D"
GUESTS = [("an ion", 0.3), ("a sugar", 0.8), ("a protein", ACROSS)]


def share(small, big, guest, n=1000):
    """The part of the square that is open for the middle of a guest."""
    a = (np.arange(n) + 0.5) * SIDE / n
    x, y = np.meshgrid(a, a)
    free = np.ones((n, n), bool)
    for (p, q), d in [(m, ACROSS) for m in small] + [(m, RIBOSOME) for m in big]:
        free &= (x - p) ** 2 + (y - q) ** 2 >= ((d + guest) / 2) ** 2
    return free.mean()


def inside(x, y, r, x0, y0, side, n=60):
    """A circle, cut at the edges of the square."""
    t = [2 * math.pi * k / n for k in range(n)]
    return [(min(max(x + r * math.cos(a), x0), x0 + side), min(max(y + r * math.sin(a), y0), y0 + side)) for a in t]


@figure("b1-01-what-fits-between", size=(FULL, 2.45), kind="particles",
        alt="The same square with 35 proteins and a ribosome three times. The shaded part is where the middle of a guest can be. For an ion almost all room between the molecules is shaded. For a sugar it is a little less. For a protein only small separate patches are left.")
def f(c):
    page(c, FULL, 2.45)
    small, big = square_50()
    open_for = [share(small, big, g) for _, g in GUESTS]
    assert open_for[0] > open_for[1] > 2 * open_for[2]
    y0, side = 1.3, SIDE * S
    for k, ((words, guest), part) in enumerate(zip(GUESTS, open_for, strict=True)):
        x0 = 0.02 + 4.61 * k
        frame(c, x0, y0, side, side, fill=FREE, color=None, layer=BACK)
        for (p, q), d in [(m, ACROSS) for m in small] + [(m, RIBOSOME) for m in big]:
            c.polygon(inside(x0 + S * p, y0 + S * q, (d + guest) / 2 * S, x0, y0, side), fill="#FFFFFF", color=None, layer=FILL)
        for p, q in small:
            ball(c, x0 + S * p, y0 + S * q, ACROSS / 2 * S, k=0.72)
        for p, q in big:
            ribosome(c, x0 + S * p, y0 + S * q, S, k=0.75)
        frame(c, x0, y0, side, side)
        c.text((x0 + side / 2, y0 + side + 0.33), STRUT + f"{words}, {guest:.1f} nm")
        c.circle((x0 + 0.3, 0.75), guest / 2 * S, n=24, fill=PROTEIN if guest > 1 else "ink", color=None)
        c.text((x0 + 0.65, 0.75), STRUT + f"open: {100 * part:.0f} percent", pos="right", gap=0)
    bar(c, 0.02, 0.25, 10 * S, "10 nm")
