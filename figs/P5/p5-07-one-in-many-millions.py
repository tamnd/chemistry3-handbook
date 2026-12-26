"""P5, Chapter 7, fig:ram-one-in-a-million. A million photons as a square, and its corner through a lens."""

import math

from _p5 import GREY, SHAKE, STRUT, page, tint

from chb.figlib import figure

SIDE, LENS = 5.6, 18
SMALL, DOT = SIDE * math.sqrt(1e-3), SIDE * 1e-3


@figure("p5-07-one-in-many-millions", size=(5.3, 2.6), kind="drawing",
        alt="Left, a large pale square for a million photons with a tiny grey square in its lower right corner, a thousandth of the area. Right, this corner drawn 18 times larger: the grey square is now wide, and beside it stands one small orange dot, the one photon with another colour.")
def million(c):
    page(c, 5.3, 2.6)
    x, y = 0.4, 0.5
    c.polygon([(x, y), (x + SIDE, y), (x + SIDE, y + SIDE), (x, y + SIDE)], fill=tint("accent", 0.9), color="light", width=0.8)
    c.polygon([(x + SIDE - SMALL, y), (x + SIDE, y), (x + SIDE, y + SMALL), (x + SIDE - SMALL, y + SMALL)], fill=GREY, color=None)
    c.text((x + SIDE / 2, y + SIDE / 2 + 0.2), STRUT + "1,000,000 photons")
    c.text((x + SIDE / 2, y + SIDE / 2 - 0.3), STRUT + "that met the sample", size="small", color="mutedtext")
    u, v, w = 8.0, 1.0, 4.9
    c.polygon([(u, v), (u + w, v), (u + w, v + w), (u, v + w)], fill=tint("accent", 0.9), color=GREY, width=1.0)
    big = LENS * SMALL
    c.polygon([(u + w - big, v), (u + w, v), (u + w, v + big), (u + w - big, v + big)], fill=GREY, color=None)
    c.circle((u + 0.9, v + 0.8), LENS * DOT / 2, color=SHAKE, width=0.3, fill=SHAKE)
    c.text((u + 0.9, v + 0.95), STRUT + "one", size="small", color=SHAKE, pos="above", gap=0)
    c.text((u + w - big / 2, v + big / 2 + 0.25), STRUT + "1000 to the side,", color="white", size="small")
    c.text((u + w - big / 2, v + big / 2 - 0.2), STRUT + "colour as before", color="white", size="small")
    c.text((u + w / 2, v + w + 0.1), STRUT + "the corner, 18 times larger", size="small", color="mutedtext", pos="above", gap=0)
    c.segment((x + SIDE + 0.02, y + SMALL), (u, v + w), color="light", width=0.7)
    c.segment((x + SIDE + 0.02, y), (u, v), color="light", width=0.7)
