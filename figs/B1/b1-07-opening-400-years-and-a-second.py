"""B1, Chapter 7, fig:enz-opening. The same link in water and in an enzyme, on an axis of time with steps of ten."""

import math

from _b1 import PROTEIN, RIGHT, STRUT, page, tint
from _b1_07 import GREY, HOUR, YEAR
from chb.figlib import FULL, figure

LONG = 400 * YEAR
STEPS = math.log10(LONG)
assert round(STEPS) == 10
NAMES = {1.0: "1 s", 60.0: "1 min", HOUR: "1 h", 24 * HOUR: "1 day", YEAR: "1 year", 100 * YEAR: "100 years"}


@figure("b1-07-opening-400-years-and-a-second", size=(FULL, 2.3), kind="graph",
        alt="An axis of time from a tenth of a second to a hundred thousand years, where each step is ten times longer than the one before it. "
            "Above one second stands an enzyme with a chain in its pocket: one link opened. Ten steps further right, at 400 years, stands a chain in "
            "water: half of the links are open.")
def draw(c):
    page(c, FULL, 2.3)
    x0, unit, y = 1.75, 0.86, 1.35
    def at(t):
        return x0 + unit * math.log10(t)
    c.arrow((x0 - 1.15, y), (x0 + 12.9 * unit, y), color="ink", width=1.1)
    for k in range(-1, 13):
        c.segment((x0 + k * unit, y - 0.09), (x0 + k * unit, y + 0.09), color="muted", width=0.9)
    for t, name in NAMES.items():
        c.segment((at(t), y - 0.2), (at(t), y), color="ink", width=1.1)
        c.text((at(t), y - 0.22), STRUT + name, pos="below", gap=1)
    c.text((x0 + 5.8 * unit, 0.28), STRUT + "time, each step ten times longer", color="mutedtext")
    # the two events
    for t, colour in ((1.0, RIGHT), (LONG, GREY)):
        c.segment((at(t), y), (at(t), 3.0), color=colour, width=1.4)
        c.circle((at(t), y), 0.11, fill=colour, color=None)
    c.arrow((at(1.0) + 0.1, 2.05), (at(LONG) - 0.1, 2.05), color="mutedtext", width=1.0, both=True)
    c.text(((at(1.0) + at(LONG)) / 2, 2.07), STRUT + "ten steps", pos="above", color="mutedtext", gap=2)
    # the enzyme with its chain
    x = at(1.0)
    c.polygon([(x - 1.1, 3.05), (x + 1.1, 3.05), (x + 1.1, 4.0), (x + 0.5, 4.0), (x + 0.42, 3.62), (x - 0.42, 3.62), (x - 0.5, 4.0), (x - 1.1, 4.0)],
              fill=tint(PROTEIN, 0.7), color=PROTEIN, width=0.9)
    _beads(c, x - 1.21, 4.18, 0.55, 5, {2})
    c.text((x - 1.35, 4.95), STRUT + "in an enzyme", pos="right", color=RIGHT, gap=0)
    c.text((x + 1.25, 3.5), STRUT + "one link", pos="right", gap=0)
    # the chain in water, with three of its six links open
    x = at(LONG)
    _beads(c, x - 1.65, 3.4, 0.55, 7, {0, 3, 4})
    c.text((x, 4.95), STRUT + "in water", color="mutedtext")
    c.text((x, 4.3), STRUT + "half of the links, 400 years")


def _beads(c, x, y, step, n, cut):
    for k in range(n - 1):
        a, b = x + k * step, x + (k + 1) * step
        if k in cut:
            c.segment((a, y), (a + 0.36 * step, y), color="ink", width=1.3)
            c.segment((b - 0.36 * step, y), (b, y), color="ink", width=1.3)
            for s in (-1, 1):
                m = (a + b) / 2 + 0.05 * s
                c.segment((m - 0.05, y - 0.14), (m + 0.05, y + 0.14), color="#BE123C", width=1.2)
        else:
            c.segment((a, y), (b, y), color="ink", width=1.3)
    for k in range(n):
        c.circle((x + k * step, y), 0.12, fill="#FFFFFF", color="ink", width=1.2)
