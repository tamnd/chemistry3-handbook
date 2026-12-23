"""E1, Chapter 4, fig:sun-hills. Fresh cream fills the valleys of the skin and is thin on the hills."""

import math

from _e1_04 import CREAM, CREAMFILL, SKIN, UVB, ground, hills, lines, page, photon, say

from chb.figlib import BACK, FULL, MAIN, figure


def thin(x):
    """The height of the surface of the cream over the floor: nearly flat, with a little of the hills in it."""
    return 2.62 + 0.13 * abs(math.cos(math.pi * (x - 0.2) / 2.2)) ** 0.45


@figure("e1-04-film-on-hills", size=(FULL, 2.3), kind="drawing",
        alt="Skin from the side, with round hills and narrow valleys. The cream over it has a nearly flat surface: it fills the valleys, and on top of the hills only a thin film is left. A wave of UVB "
            "passes the thin film on a hill, and another one ends in a valley that is full of cream.")
def section(c):
    page(c, FULL, 2.3)
    top = hills(0.2, 9.0, 1.55, 1.0, 2.2, 176)
    c.path([(top[0][0], top[0][1]), *[(x, thin(x)) for x, _ in top], *reversed(top)], closed=True, color=None, fill=CREAMFILL, layer=BACK)
    c.path([(x, thin(x)) for x, _ in top], color=CREAM, width=1.2)
    ground(c, top, 0.5, SKIN)
    say(c, 4.6, 0.95, "skin")
    photon(c, (4.6, 5.4), (4.6, 1.95), UVB, 0.12, 8, 1.7)
    photon(c, (5.7, 5.4), (5.7, 2.15), UVB, 0.12, 8, 1.7)
    say(c, 4.35, 4.9, "UVB", UVB, "left")
    for q, y, words in (((2.4, 2.67), 4.0, ("thin on a hill",)), ((7.9, 2.3), 4.0, ("thick in a valley",))):
        c.arrow((q[0], y - 0.3), (q[0], q[1] + 0.05), color="ink", width=0.9, layer=MAIN)
        lines(c, q[0], y, words)
    lines(c, 9.5, 4.4, ("The label counts cream", "on each square centimetre.", "It does not say where", "that cream lies."), pos="right")
