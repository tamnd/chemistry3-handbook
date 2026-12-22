"""F1, Chapter 8, fig:vec-lid-rule. Turn a lid from a to b: it moves along the vector product."""

import math

import numpy as np
from _f1_08 import FIRST, SECOND, SUM, Stage

from chb.figlib import FULL, figure, tint

STEEL, GLASS = "#C9CED6", "#DCEBF2"


def tube(s, r, low, high, fill, lift):
    """An upright cylinder as its outline and its top."""
    n, half = 60, math.radians(s.how["turn"])
    ring = [np.array([r * math.cos(t), 0, r * math.sin(t)]) for t in np.linspace(half, half + math.pi, n)]
    s.parts.append((lift, lambda: s.c.polygon([s.at(p + [0, high, 0]) for p in ring] + [s.at(p + [0, low, 0]) for p in reversed(ring)],
                                              fill=fill, color="ink", width=0.8)))
    top = [s.at([r * math.cos(t), high, r * math.sin(t)]) for t in np.linspace(0, 2 * math.pi, 2 * n)]
    s.parts.append((lift + 0.01, lambda: s.c.polygon(top, fill=tint(fill, 0.35), color="ink", width=0.8)))


@figure("f1-08-lid-rule", size=(FULL, 2.7), panels=2, kind="drawing",
        alt="Two jars with a lid. On the left the arrow a on the lid points to the right and the arrow b points to the back. The lid "
            "turns from a to b, comes up, and the product points up. On the right the names are exchanged. The lid turns the other way, "
            "goes down, and the product points down.")
def lid_rule(left, right):
    for c, up in ((left, True), (right, False)):
        s = Stage(c, turn=-28, tilt=32, scale=1.0)
        tube(s, 1.35, -1.6, -0.45, GLASS, -9)
        tube(s, 1.5, -0.5, 0.0, STEEL, -5)
        east, north = np.array([1.0, 0, 0]), np.array([0, 0, -1.0])
        assert np.allclose(np.cross(east, north), [0, 1, 0])
        first, second = (east, north) if up else (north, east)
        s.arrow([0, 0, 0], first, color=FIRST)
        s.arrow([0, 0, 0], second, color=SECOND)
        arc = [s.at([0.62 * math.cos(t), 0, -0.62 * math.sin(t)]) for t in np.linspace(0.12, math.pi / 2 - 0.12, 30)]
        s.parts.append((5, lambda arc=arc if up else arc[::-1]: c.path(arc, color="ink", width=1.1, arrow="->")))
        if up:
            s.arrow([0, 0, 0], [0, 2.0, 0], color=SUM, width=2.4)
        s.show()
        if not up:
            c.arrow((0, -1.75), (0, -2.75), color=SUM, width=2.4)
        c.label(s.at(first), r"\mathbf{a}", pos="right", gap=4, color=FIRST)
        c.label(s.at(second), r"\mathbf{b}", pos="right", gap=4, color=SECOND)
        c.label((0.0, 1.35) if up else (0.0, -2.4), r"\mathbf{a}\times\mathbf{b}", pos="left" if up else "right", gap=6, color=SUM)
        c.view(-2.2, 2.6, -2.85, 1.9)
        c.caption = "from a to b: the lid opens and comes up" if up else "a and b exchanged: it closes and goes down"
