"""F2, Chapter 4, fig:wei-pipette-in-five. Five pictures of a trained hand with a pipette, from the rinse to the last drop."""

import math

from _f2_04 import PUSH, SKIN, STEEL, WATER, tint
from _f2_04_pipette import bulb, glass, outline, pipette

from chb.figlib import FULL, figure

SHAPE = outline(low=6, body=5, high=6)
MARK, TOP = 13.0, 17.0


def tilted(c, level):
    """A small glass, tilted so that its left wall touches the tip at (-1.9, 3.2), with water to the height `level`."""
    u, v = math.sin(math.radians(14)), math.cos(math.radians(14))
    x, y, base = -0.94, -1.0, 5.0
    right = (x + base * v, y + base * u)
    top = max(level, right[1] + 0.25)
    c.path([(x, y), right, (right[0] - (top - right[1]) * u / v, top), (x - (top - y) * u / v, top)], closed=True, fill=tint(WATER, 0.72), color=None)
    c.segment((x - (top - y) * u / v, top), (right[0] - (top - right[1]) * u / v, top), color=WATER, width=0.8)
    c.path([(x - 6 * u, y + 6 * v), (x, y), right, (right[0] - 6 * u, right[1] + 6 * v)], width=1.0)


@figure("f2-04-pipette-in-five", size=(FULL, 2.8), panels=5, cols=5, kind="apparatus",
        alt="Five steps. A: a little of the solution runs round in the pipette, which lies nearly level. B: the pipette stands deep in the solution and is filled "
            "above the ring. C: a paper towel wipes the outside. D: the tip on a wall, the solution sinks to the ring. E: the tip on the wall of a tilted flask, it runs out.")
def five(a, b, d, e, f):
    for c, cap in ((a, "rinse"), (b, "fill"), (d, "wipe"), (e, "to the ring"), (f, "let out")):
        c.view(-4.6, 4.6, -1.4, 22.5)
        c.caption = cap
    # rinse: the pipette lies nearly level, so it is drawn short and slanting
    pipette(a, (-4.0, 5.2), level=9.6, low=6.3, mark=MARK, shape=SHAPE, lean=27)
    a.path([(-1.9 + 1.5 * math.cos(math.radians(t)), 15.2 + 1.1 * math.sin(math.radians(t))) for t in range(200, -61, -20)], color=PUSH, width=1.1, arrow="->")
    pipette(b, (0, 0), level=14.6, mark=MARK, shape=SHAPE)
    glass(b, 0, -1, 6, 6, 4.4)
    bulb(b, (0, TOP + 0.2), size=0.9)
    pipette(d, (0, 2.5), level=14.6, mark=MARK, shape=SHAPE)
    d.polygon([(-1.5, 3.2), (1.6, 3.0), (1.9, 6.2), (-1.3, 6.6)], fill="white", width=0.8)
    d.path([(-0.9, 5.7), (1.2, 5.5)], color=tint(STEEL, 0.5), width=0.6)
    d.path([(-0.9, 4.6), (1.2, 4.4)], color=tint(STEEL, 0.5), width=0.6)
    d.path([(2.9, 6.6), (2.9, 2.6)], color=SKIN, width=1.4, arrow="->")
    pipette(e, (-1.9, 3.2), level=MARK, mark=MARK, shape=SHAPE)
    tilted(e, 0.0)
    e.path([(0.4, 18.6), (0.4, 16.4)], color=WATER, width=1.2, arrow="->")
    pipette(f, (-1.9, 3.2), level=5.0, mark=MARK, shape=SHAPE)
    tilted(f, 1.4)
    f.segment((-1.83, 3.1), (-1.38, 1.4), color=WATER, width=2.0)
    f.path([(0.4, 10.6), (0.4, 7.4)], color=WATER, width=1.2, arrow="->")
