"""P2, Chapter 8, fig:pro-water-ions-count. How rare the ions of pure water are: one pair in 550 million molecules."""

import math

from _p2_08 import ACID, BASE, KW

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

WATER = 997.0 / 18.015                                 # mol/L at 25 °C
RATIO = WATER / math.sqrt(KW)                          # molecules for each H3O+
SIDE = math.sqrt(RATIO) / 1000                         # m, when each molecule is a square of 1 mm
assert round(RATIO / 1e8, 1) == 5.5 and round(SIDE, 1) == 23.5
PERSON = 1.7


def rect(c, p, w, h, **k):
    (x, y) = p
    c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, **k)


@figure("p2-08-water-ions-count", size=(FULL, 2.55), kind="drawing",
        alt="Left: a square floor with a side of 23.5 metres and a person 1.7 metres tall in front of it. A small frame "
            "on the floor is enlarged at the right: a field of small squares, each 1 millimetre wide, one for each "
            "molecule of water. One of them is dark. On the whole floor there is one such square for H3O+ and one "
            "for OH-.")
def water_ions_count(c):
    k = 0.2                                            # drawing units for a metre
    s = k * SIDE
    rect(c, (0, 0), s, s, width=1.0, fill="#F4F6F8")
    for i in range(1, 24):                             # a line at each metre
        c.segment((i * k, 0), (i * k, s), color="muted", width=0.25, opacity=0.6)
        c.segment((0, i * k), (s, i * k), color="muted", width=0.25, opacity=0.6)
    c.segment((0, -0.25), (s, -0.25), width=0.6, arrow="<->")
    c.text((s / 2, -0.25), "23.5 m", pos="below", tick=True)
    x, h = -0.45, k * PERSON                           # the person, to scale
    c.circle((x, h - 0.045), 0.045, n=24, fill="ink", color=None)
    c.segment((x, h - 0.08), (x, 0.15), width=1.6)
    c.segment((x, 0.17), (x - 0.05, 0), width=1.0)
    c.segment((x, 0.17), (x + 0.05, 0), width=1.0)
    ox, oy = 3.1, 3.2                                  # the place of the ion on the floor
    c.circle((ox, oy), 0.09, n=32, color=ACID, width=1.0)
    c.circle((1.2, 1.1), 0.09, n=32, color=BASE, width=1.0)
    c.label((1.29, 1.1), "\\mathrm{OH^-}", pos="right", color=BASE, tick=True, gap=2)
    X, Y, W = 7.0, 0.35, 4.0                           # the enlarged part, 20 by 20 squares
    c.segment((ox, oy + 0.09), (X, Y + W), color="muted", width=0.6, dash="dashed")
    c.segment((ox, oy - 0.09), (X, Y), color="muted", width=0.6, dash="dashed")
    n, d = 20, W / 20
    for i in range(n):
        for j in range(n):
            hit = (i, j) == (11, 12)
            rect(c, (X + i * d + 0.02, Y + j * d + 0.02), d - 0.04, d - 0.04, color=None, layer=FILL,
                   fill=ACID if hit else "#D5DDE6")
    rect(c, (X, Y), W, W, width=1.0)
    c.text((X + W / 2, -0.25), "each square is 1 mm wide: one molecule", pos="below", tick=True)
    c.label((X + W + 0.25, Y + 12.5 * d), "\\mathrm{H_3O^+}", pos="right", color=ACID)
    c.segment((X + 12 * d, Y + 12.5 * d), (X + W + 0.25, Y + 12.5 * d), color=ACID, width=0.8)
    c.view(-0.8, 12.4, -0.85, 4.8)
