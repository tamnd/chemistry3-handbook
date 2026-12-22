"""P1, Chapter 1, fig:ato-air-between. The air as many people draw it, and molecules with nothing between them.

The pairs in the right box stand for nitrogen and oxygen. They are far too close together: in the air of a room each molecule
has a cube with an edge of 3.45 nm, ten times the width of a molecule.
"""

import math
import random

from _p1_01 import GRAIN, MARK, NA

from chb.figlib import FULL, figure, tint

COLOURS = "real"   # dark mode of the site keeps them
EDGE = (24.79e-3 / NA) ** (1 / 3) * 1e9                # nm
assert f"{EDGE:.2f}" == "3.45" and f"{1 / 24.79 * NA / 1e22:.1f}" == "2.4"


@figure("p1-01-air-between", size=(FULL, 2.7), kind="particles",
        alt="Two boxes. The left one is filled with pale blue, and dots swim in it: a question asks of what the blue is made. "
            "The right one is empty but for twelve pairs of balls. An arrow points to the space between them: nothing.")
def air_between(c):
    w, h, x1 = 5.6, 4.6, 7.4
    c.path([(0, 0), (w, 0), (w, h), (0, h)], closed=True, fill=tint(MARK, 0.72), width=0.9)
    c.path([(x1, 0), (x1 + w, 0), (x1 + w, h), (x1, h)], closed=True, width=0.9)
    rnd = random.Random(4)
    spots = []
    while len(spots) < 12:
        q = (0.45 + (w - 0.9) * rnd.random(), 0.45 + (h - 0.9) * rnd.random())
        if all(math.dist(q, s) > 0.95 for s in spots) and math.dist(q, (2.6, 2.3)) > 0.9:
            spots.append(q)
    for i, (x, y) in enumerate(spots):
        c.circle((x, y), 0.17, fill=GRAIN, color=None)
        t = rnd.uniform(0, math.pi)
        fill = tint("#C30503", 0.35) if i % 5 == 0 else tint("#3050F8", 0.45)
        for s in (-1, 1):
            c.circle((x1 + x + s * 0.11 * math.cos(t), y + s * 0.11 * math.sin(t)), 0.17, fill=fill, width=0.5)
    c.text((w / 2, h + 0.35), "dots in \N{LEFT DOUBLE QUOTATION MARK}air\N{RIGHT DOUBLE QUOTATION MARK}")
    c.text((x1 + w / 2, h + 0.35), "the air is the molecules")
    c.arrow((w / 2 - 0.2, -0.3), (2.6, 2.1), width=0.8)
    c.text((w / 2, -0.55), "Of what is this made?")
    c.arrow((x1 + w / 2 - 0.2, -0.3), (x1 + 2.6, 2.1), width=0.8)
    c.text((x1 + w / 2, -0.55), "Here is nothing.")
