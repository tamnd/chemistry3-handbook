"""P1, Chapter 5, fig:lin-falling-electron. What a small sun with one planet foretells, and what the lamp shows: an electron
that gives light on its circle must fall in, and it gives all colours on the way."""

import math

from _p1_05 import CODES, Strip

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

NEG = "#1D4ED8"


def spiral(cx, cy, u):
    """The place when the radius is the part u of the first one. The radius falls as the cube root of the time that is left,
    and the electron runs faster and faster: the law of the falling circle."""
    r = 1.85 * u
    a = 2 * math.pi * 5.0 * (1 - u ** 1.5)
    return cx + r * math.cos(a), cy + r * math.sin(a)


@figure("p1-05-falling-electron", size=(FULL, 2.1), kind="drawing",
        alt="On the left an electron runs round a nucleus on a path that winds inward and ends in the nucleus. On the right "
            "are two strips of a spectrum. The upper one, for the falling electron, has all colours without a gap. The "
            "lower one, for a lamp with hydrogen, has four lines on a dark ground.")
def falling_electron(c):
    cx, cy = 2.1, 1.9
    n = 700
    pts = [spiral(cx, cy, 1 - 0.95 * i / n) for i in range(n + 1)]
    c.path(pts, color=NEG, width=0.9)
    c.circle((cx, cy), 0.11, color=None, fill="#B91C1C")
    c.circle(pts[0], 0.12, color=None, fill=NEG)
    c.text((cx + 1.95, cy + 0.12), "electron", pos="above right", gap=1, size="footnotesize", color=NEG)
    c.text((cx, cy - 2.0), "the path if nothing forbids it", pos="below", gap=2, size="footnotesize")
    x0, x1 = 6.3, 12.7
    Strip(c, x0, x1, 2.55, 3.35).ground().band()
    c.text((x0, 3.35), "light of the falling electron", pos="above right", gap=2, size="footnotesize")
    Strip(c, x0, x1, 0.75, 1.55).ground().lines(CODES["H"], width=1.8).scale()
    c.text((x0, 1.55), "light of a lamp with hydrogen", pos="above right", gap=2, size="footnotesize")
