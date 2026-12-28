"""M3, Chapter 9, fig:lum-inout. The energy of a phosphor: blue in, yellow out, two small steps into the net."""

import math

from _m3_09 import BLUE, MARK, WARM, page, ray, words

from chb.figlib import FULL, figure

H = 2.75
COLOURS = "real"
HC = 1239.84198
IN, OUT = HC / 450, HC / 560
assert (round(IN, 2), round(OUT, 2), round(IN - OUT, 2)) == (2.76, 2.21, 0.54)


@figure("m3-09-in-blue-out-yellow", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="Two valleys, one low and one high, the high one a little to the right. A blue arrow goes straight up from the floor of the low valley to the wall of the high one, 2.76 electronvolts. A small wavy step leads down to "
            "its floor. A yellow arrow goes down, 2.21 electronvolts, to the wall of the low valley, and a second small step leads back to the floor.")
def inout(c):
    page(c, FULL, H)
    x1, x2, y1, k = 5.0, 6.35, 0.95, 0.24
    high = 1.35                                             # centimetres for one electronvolt
    step = (IN - OUT) / 2 * high                            # each of the two steps, drawn equal
    k = step / (x2 - x1) ** 2
    y2 = y1 + IN * high - step
    assert abs((y2 - (y1 + step)) / high - OUT) < 1e-9
    for x0, y0 in ((x1, y1), (x2, y2)):
        c.path([(x0 + 2.2 * (i / 30 - 1), y0 + k * (2.2 * (i / 30 - 1)) ** 2) for i in range(61)], color="ink", width=1.8)
    ray(c, [(x1, y1), (x1, y1 + IN * high)], colour=BLUE, width=2.8)
    ray(c, [(x2, y2), (x2, y1 + step)], colour="#EAB308", width=2.8)
    for a, b in (((x1, y1 + IN * high), (x2, y2)), ((x2, y1 + step), (x1, y1))):
        n = 60
        c.path([(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * (i / n) ** (0.6 if a[0] < b[0] else 1) + 0.055 * math.sin(2 * math.pi * 6 * i / n)) for i in range(4, n + 1)], color=WARM, width=1.2, arrow="->", layer=MARK)
    words(c, x1 - 0.2, 2.9, ["in: blue,", "450 nm, 2.76 eV"], pos="left", gap=0, colour=BLUE)
    words(c, x2 + 0.25, 2.9, ["out: yellow,", "560 nm, 2.21 eV"], pos="right", gap=0, colour="#A16207")
    words(c, 9.0, y2 + 0.25, ["the neighbours move:", "warmth"], pos="right", gap=0, colour=WARM)
    words(c, 9.0, y1 + 0.2, ["the neighbours move", "back: warmth"], pos="right", gap=0, colour=WARM)
    c.path([(1.3, 0.75), (1.3, 6.3)], color="ink", width=1.0, arrow="->")
    words(c, 1.05, 6.6, "energy", pos="right", gap=0, colour="mutedtext")
    words(c, 5.7, 0.3, "places of the neighbours", colour="mutedtext")
