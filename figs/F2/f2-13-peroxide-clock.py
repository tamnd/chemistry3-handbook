"""F2, Chapter 13, fig:was-clock. A sketch of what grows in an open bottle of a peroxide former. No numbers: the speed differs from bottle to bottle."""

import math

from _f2_01 import HOT
from _f2_13_store import GOOD, SOLVENT, bottle, words

from chb.figlib import FULL, figure


@figure("f2-13-peroxide-clock", size=(0.75 * FULL, 2.4), kind="graph",
        alt="A sketch without numbers. Across: time since the bottle was opened. Up: peroxides in the bottle. The line stays low at first and then climbs faster and faster. A dashed line marks the day on the "
            "label, while the line is still low: the bottle leaves the store. Two bottles below the axis, at the start and at the end, look the same.")
def clock(c):
    c.view(0, 10.05, -0.05, 5.19)
    x0, y0 = 1.0, 1.95
    c.arrow((x0, y0), (9.8, y0), width=1.1)
    c.arrow((x0, y0), (x0, 5.0), width=1.1)
    words(c, x0 + 0.15, 4.85, "peroxides in the bottle", pos="right")
    words(c, 5.3, 1.6, "time since it was opened")
    pts = [(x0 + 8.2 * t / 40, y0 + 2.75 * (math.exp(3.6 * t / 40) - 1) / (math.exp(3.6) - 1)) for t in range(41)]
    c.path(pts, color=HOT, width=1.8)
    c.segment((4.4, y0), (4.4, 4.1), color=GOOD, width=1.3, dash="dashed")
    words(c, 4.4, 4.35, "the day on the label", color=GOOD)
    bottle(c, x0 + 0.45, 0.05, (), SOLVENT, w=0.95, h=1.45)
    bottle(c, 9.2, 0.05, (), SOLVENT, w=0.95, h=1.45)
    c.segment((2.2, 0.7), (8.4, 0.7), color="muted", width=0.8)
    c.arrow((2.6, 0.7), (2.05, 0.7), color="muted", width=0.8)
    c.arrow((8.0, 0.7), (8.6, 0.7), color="muted", width=0.8)
    words(c, 5.3, 0.4, "both look the same", color="muted")
