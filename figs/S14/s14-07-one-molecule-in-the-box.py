"""S14, Chapter 7, fig:rng-one-molecule. Two crystals from above: two molecules in each box, and one."""

import math

import numpy as np
from _s14 import page
from _s14_07 import RED, SHARED

from chb.figlib import FULL, figure, tint

A, B = np.array([1.75, 0.0]), np.array([0.25, 1.35])


def plate(c, at, lean, colour):
    """A flat ring that we see from one side: a hexagon pressed together, leaning by `lean` degrees."""
    a = math.radians(lean)
    u, v = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
    c.polygon([at + 0.46 * math.cos(math.radians(60 * k)) * u + 0.17 * math.sin(math.radians(60 * k)) * v for k in range(6)],
              fill=tint(colour, 0.45), color="ink", width=0.9)


@figure("s14-07-one-molecule-in-the-box", size=(FULL, 2.15), kind="crystal",
        alt="Two crystals from above, each with nine equal boxes in three rows. Left, each box has two flat molecules that lean in different "
            "directions. Right, each box has one molecule, and all of them lean in the same direction.")
def boxes(c):
    page(c, FULL, 2.15)
    for x0, two in ((0.35, True), (7.35, False)):
        o = np.array([x0, 1.05])
        for i in range(4):
            c.segment(o + i * A, o + i * A + 3 * B, color="muted", width=0.9)
            c.segment(o + i * B, o + i * B + 3 * A, color="muted", width=0.9)
        for i in range(3):
            for j in range(3):
                q = o + i * A + j * B
                if two:
                    plate(c, q + 0.27 * A + 0.3 * B, 50, SHARED)
                    plate(c, q + 0.73 * A + 0.7 * B, -50, "#D97706")
                else:
                    plate(c, q + 0.5 * A + 0.5 * B, 35, SHARED)
        c.path([o, o + A, o + A + B, o + B], closed=True, color=RED, width=2.0)
        c.text((x0 + 2.9, 0.4), "two molecules in each box" if two else "one molecule in each box", size="small")
