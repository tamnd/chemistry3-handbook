"""E1, Chapter 2, fig:hai-zoomed. One hair in five looks, each closer than the one before."""

import math

from _e1 import page
from _e1_02 import FILL, HAIR, INSIDE, STRUT, bridge, fibre, ground

from chb.figlib import FULL, figure

SULFUR_RADIUS = 0.105                                   # nm, cordero2008
R, Y = 1.16, 3.0
XS = (1.3, 4.0, 6.7, 9.4, 12.1)


def rope(c, x, y0, y1, a, turn, colour, width):
    """Two strands that are wound round each other, from the bottom to the top."""
    pts = [[(x + s * a * math.cos(2 * math.pi * turn * t), y0 + (y1 - y0) * t) for t in [j / 60 for j in range(61)]] for s in (1, -1)]
    for p in pts:
        c.path(p, color=colour, width=width)


@figure("e1-02-hair-zoomed-five-times", size=(FULL, 2.25), kind="drawing",
        alt="Five round frames in a row. First a whole hair, 70 micrometres wide. Then its coat of scales, 4 micrometres thick. Then long dead cells side by "
            "side, each about 4 micrometres wide. Then threads like ropes, 9 nanometres from one to the next. Last two chains with a bridge of two sulfur "
            "atoms, 0.21 nanometres long.")
def five_looks(c):
    page(c, FULL, 2.25)
    assert f"{2 * SULFUR_RADIUS:.2f}" == "0.21" and round(52 / 6.5) * 0.5 == 4
    for x in XS:
        c.circle((x, Y), R, color=None, fill="white", layer=FILL)
    fibre(c, XS[0] - 0.93, XS[0] + 0.93, Y, 1.0, step=0.31, lift=0.03)
    ground(c, XS[1] - 0.93, XS[1] + 0.93, Y - 0.68, Y + 0.12, step=0.46, lift=0.14, plate=0.3)
    for k in range(5):                                                       # dead cells: long and pointed
        x = XS[2] - 0.74 + 0.37 * k
        for y in ((Y - 0.42, Y + 0.44) if k % 2 else (Y,)):
            h = 0.4 if k % 2 else 0.62
            pts = [(x + 0.16 * math.sin(math.pi * t), y - h + 2 * h * t) for t in [j / 20 for j in range(21)]]
            c.path(pts + [(2 * x - a, b) for a, b in reversed(pts)], closed=True, color=HAIR, width=0.8, fill=INSIDE)
    for k in range(4):
        rope(c, XS[3] - 0.69 + 0.46 * k, Y - 0.72, Y + 0.72, 0.13, 2.2, HAIR, 1.3)
    for s in (1, -1):
        c.path([(XS[4] + s * (0.56 + 0.07 * (-1) ** j), Y - 0.8 + 0.2 * j) for j in range(9)], color="ink", width=1.3)
    bridge(c, (XS[4] - 0.49, Y), (XS[4] + 0.49, Y), r=0.15, width=2.4)
    for a, b in zip(XS, XS[1:], strict=False):
        c.path([(a + 0.14, Y + 0.14), (a + 0.14, Y - 0.14), (a - 0.14, Y - 0.14), (a - 0.14, Y + 0.14)], closed=True, color="#BE123C", width=0.9)
        c.segment((a + 0.14, Y + 0.14), (b - 0.42 * R, Y + 0.905 * R), color="#BE123C", width=0.6)
        c.segment((a + 0.14, Y - 0.14), (b - 0.42 * R, Y - 0.905 * R), color="#BE123C", width=0.6)
    for x in XS:
        c.circle((x, Y), R, color="ink", width=1.1)
    words = (("a hair", r"\qty{70}{\micro m}"), ("its scales", r"\qty{4}{\micro m}"), ("dead cells", r"\qty{4}{\micro m}"), ("threads", r"\qty{9}{nm}"), ("sulfur bridge", r"\qty{0.21}{nm}"))
    for k, (x, (name, wide)) in enumerate(zip(XS, words, strict=True)):
        c.text((x, 4.75), STRUT + str(k + 1), color="mutedtext")
        c.text((x, 1.3), STRUT + name)
        c.text((x, 0.75), wide, color="mutedtext")
