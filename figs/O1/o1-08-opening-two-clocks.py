"""O1, Chapter 8, fig:sub-opening. The exchange of 1935 with its two clocks: 3.00 and 2 x 2.88, in 10^-5 mol/(L s)."""

import math

import numpy as np
from _o1_08 import EXCHANGE, IN, OUT, TURNED, TURNING, arrow, ball, page, tint, words

from chb.figlib import FULL, figure

FIRST, SECOND = np.mean(EXCHANGE), 2 * np.mean(TURNING)
assert round(FIRST, 2) == 3.00 and round(SECOND, 2) == 5.75


def dial(c, x, y, r, value, colour):
    """A dial from 0 to 7, with its zero on the left."""
    way = lambda v: math.radians(210 - 240 * v / 7)
    c.circle((x, y), r, fill="white", color="ink", width=1.2)
    ts = np.linspace(way(0), way(value), 60)
    c.polygon([(x, y)] + [(x + 0.52 * r * math.cos(t), y + 0.52 * r * math.sin(t)) for t in ts], fill=tint(colour, 0.75), color=None)
    for k in range(8):
        u = np.array([math.cos(way(k)), math.sin(way(k))])
        c.segment((x, y) + 0.86 * r * u, (x, y) + 0.97 * r * u, color="ink", width=0.9)
        c.text((x, y) + 0.7 * r * u, str(k), color="mutedtext")
    u = np.array([math.cos(way(value)), math.sin(way(value))])
    c.path([(x, y) - 0.14 * r * u, (x, y) + 0.55 * r * u], color=colour, width=2.0)
    c.circle((x, y), 0.09, fill=colour, color=None)


@figure("o1-08-opening-two-clocks", size=(FULL, 2.75), kind="drawing",
        alt="A flask in the middle with molecules of 2-iodooctane as short chains with a ball at one end, and iodide ions as separate balls. From "
            "it a line leads to a dial on the left, for the new iodine in the molecules, with its hand at 3.0, and another line to a dial on "
            "the right, for the molecules lost for the light, with its hand at 5.8. Both dials go from 0 to 7.")
def opening(c):
    page(c, FULL, 2.75)
    # the flask
    x, y = 6.73, 1.0
    c.polygon([(x - 1.75, y), (x + 1.75, y), (x + 0.95, y + 2.6), (x - 0.95, y + 2.6)], fill=tint("#E9C46A", 0.72), color=None)
    c.path([(x - 0.42, y + 5.0), (x - 0.42, y + 4.2), (x - 1.75, y + 0.12), (x - 1.65, y), (x + 1.65, y), (x + 1.75, y + 0.12), (x + 0.42, y + 4.2),
            (x + 0.42, y + 5.0)], color="ink", width=1.2)
    c.segment((x - 0.52, y + 5.0), (x + 0.52, y + 5.0), color="ink", width=1.6)
    for px, py, turned in ((-1.05, 0.42, 0), (0.15, 0.5, 1), (-0.75, 1.2, 0), (0.42, 1.38, 0), (-0.35, 2.02, 1)):
        c.path([(x + px + 0.15 + 0.13 * k, y + py + (0.05 if k % 2 else -0.05)) for k in range(5)], color=TURNED if turned else IN, width=1.6)
        ball(c, (x + px, y + py), 0.16, OUT if not turned else "ink")
    for px, py, new in ((-0.17, 0.83, 0), (1.2, 0.38, 1), (0.75, 0.92, 0), (-1.12, 0.92, 1), (0.6, 2.05, 0)):
        ball(c, (x + px, y + py), 0.16, "ink" if new else OUT)
    dial(c, 2.0, 4.05, 1.75, FIRST, "ink")
    dial(c, 11.46, 4.05, 1.75, SECOND, TURNED)
    arrow(c, (x - 1.35, y + 2.9), (3.95, 4.05), "muted")
    arrow(c, (x + 1.35, y + 2.9), (9.5, 4.05), "muted")
    words(c, 2.0, 1.75, "new iodine", "ink")
    words(c, 2.0, 1.28, "in the molecules")
    words(c, 11.46, 1.75, "molecules lost", TURNED)
    words(c, 11.46, 1.28, "for the light", TURNED)
    words(c, 2.0, 0.55, "%.1f" % FIRST, "ink")
    words(c, 11.46, 0.55, "%.1f" % SECOND, TURNED)
    words(c, x, 0.5, "one reaction")
