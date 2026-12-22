"""F1, Chapter 4, fig:slo-bend. A curve that bends up, one that bends down, and one that does both, each with a chord."""

import math

from _f1_04 import AIR, OTHER, SLOPE, THIRD

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def leap(x):
    return 2 + 1.6 * math.tanh(1.3 * (x - 2))


PIECES = (("(a) bends up", lambda x: 0.4 + 0.2 * x * x, OTHER, (0.6, 3.6)),
          ("(b) bends down", lambda x: 3.8 - 0.2 * (4 - x) ** 2, SLOPE, (0.4, 3.4)),
          ("(c) first up, then down", leap, AIR, None))
for _, f0, _, ends in PIECES[:2]:
    a, b = ends
    side = (f0(a) + f0(b)) / 2 - f0((a + b) / 2)
    assert (side > 0) == (f0 is PIECES[0][1])


@figure("f1-04-bend", size=(FULL, 2.0), kind="graph",
        alt="Three curves. (a) A curve like a cup, and a dashed chord above it. (b) A curve like a cap, and a dashed chord "
            "below it. (c) A curve that is first a cup and then a cap. A dot marks the place where it is steepest and the "
            "bend changes.")
def bend(c):
    for i, (name, fn, colour, ends) in enumerate(PIECES):
        f = ph.Frame(c, (0, 4), (0, 4.2), box=(7.2 * i, 0, 7.2 * i + 5.8, 5.2))
        f.axes("", "", "", "", xticks=(), yticks=(), over=0.2)
        c.text((7.2 * i, 6.1), name, pos="right", gap=0)
        if ends:
            a, b = ends
            c.curve(f.fn(fn, 0.1, 3.95), color=colour, width=1.8)
            c.segment(f(a, fn(a)), f(b, fn(b)), color="ink", width=1.0, dash="dashed")
            c.points([f(a, fn(a)), f(b, fn(b))], color="ink", r=2.4)
        else:
            c.curve(f.fn(fn, 0.1, 2), color=OTHER, width=1.8)
            c.curve(f.fn(fn, 2, 3.95), color=SLOPE, width=1.8)
            c.points([f(2, 2)], color=THIRD, r=3)
            c.text(f(2.25, 1.85), "steepest", pos="right", color=THIRD, gap=0)
