"""P3, Chapter 7, fig:pot-why-they-fit. A net of water with gaps, and the end of an alcohol molecule in a gap."""

import math

from _p3 import page
from _p3_07 import ALCOHOL, WATER, tint, words

from chb.figlib import BACK, FULL, figure
from chb.figlib import particles as pt

COLOURS = "real"
SIDE = 1.02


def ring(x, y):
    return [(x + SIDE * math.cos(math.radians(60 * k + 30)), y + SIDE * math.sin(math.radians(60 * k + 30))) for k in range(6)]


def net(c, x0, y0):
    """Six rings side by side: the corners are water molecules, the sides are the holds between them."""
    w, h = SIDE * math.sqrt(3), SIDE * 1.5
    corners, sides, centres = set(), set(), []
    for row, n in ((0, 3), (1, 2), (2, 3)):
        for i in range(n):
            p = (x0 + w * (i + 0.5 * (row == 1)), y0 + h * row)
            centres.append(p)
            r = [(round(a, 3), round(b, 3)) for a, b in ring(*p)]
            corners |= set(r)
            sides |= {tuple(sorted((r[k], r[(k + 1) % 6]))) for k in range(6)}
    for a, b in sorted(sides):
        c.segment(a, b, color=tint(WATER, 0.3), width=0.9, dash="dotted", layer=BACK)
    for p in sorted(corners):
        c.circle(p, 0.2, color=WATER, width=0.8, fill=tint(WATER, 0.45))
    return centres


@figure("p3-07-why-they-fit", size=(FULL, 2.7), kind="particles",
        alt="On the left a net of water molecules in rings of six with empty gaps in the middle of the rings. On the right the same net, and the "
            "end of an alcohol molecule sits in the gap of the middle row. A drawing, not to scale.")
def fit(c):
    page(c, FULL, 2.7)
    a = net(c, 1.5, 1.85)
    words(c, (a[0][0] + SIDE * math.sqrt(3), 0.35), "a net with gaps")
    b = net(c, 8.6, 1.85)
    x, y = b[3]
    for dx, dy, r, t in ((-0.23, 0.0, 0.3, "C"), (0.23, 0.12, 0.3, "C")):
        c.circle((x + dx, y + dy), r, color=ALCOHOL, width=0.9, fill=tint(ALCOHOL, 0.5))
    c.segment((x + 0.5, y + 0.2), (x + SIDE * math.cos(math.radians(30)) - 0.15, y + SIDE * 0.5 - 0.1), color=ALCOHOL, width=1.4)
    p = (x + SIDE * math.cos(math.radians(30)), y + SIDE * 0.5)
    c.circle(p, 0.2, color=ALCOHOL, width=1.0, fill="#D9480F")
    words(c, (b[0][0] + SIDE * math.sqrt(3), 0.35), "alcohol in a gap", color=ALCOHOL)
    pt.not_to_scale(c, (6.75, 6.6))
