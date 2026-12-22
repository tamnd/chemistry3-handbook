"""F1, Chapter 4, fig:slo-prob-which-tangent. Four lines through a point of a curve, two of them tangents."""

import math

from _f1_04 import AIR, SLOPE

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def leap(x):
    return 2 + 1.5 * math.tanh(1.2 * (x - 2))


def wave(x):
    return 0.9 + 0.55 * (x - 1.1) ** 2 * (3.6 - x)     # flat at 1.1, where the value is 0.9


def hill(x):
    return 3.6 - 0.55 * (x - 2) ** 2


def true(fn, x, h=1e-5):
    return (fn(x + h) - fn(x - h)) / (2 * h)


def meets(fn, at, slope, lo=0.1, hi=3.9, n=4000):
    """How often the line through the point at `at` meets the curve in the picture."""
    xs = [lo + (hi - lo) * (i + 0.5) / n for i in range(n)]
    gap = [fn(x) - fn(at) - slope * (x - at) for x in xs]
    crossings = sum(1 for a, b in zip(gap, gap[1:], strict=False) if a * b < 0)
    touches = sum(1 for a, b, d in zip(gap, gap[1:], gap[2:], strict=False) if abs(b) < abs(a) and abs(b) < abs(d) and a * d > 0 and abs(b) < 1e-5)
    return crossings + touches


PANELS = (("(a)", leap, 2.0, 3.6), ("(b)", wave, 1.1, 0.0), ("(c)", hill, 0.9, (hill(2.4) - hill(0.9)) / 1.5), ("(d)", leap, 2.0, 1.8))
assert [abs(true(fn, x) - s) < 1e-6 for _, fn, x, s in PANELS] == [False, True, False, True]
assert [meets(fn, x, s) for _, fn, x, s in PANELS] == [1, 2, 2, 1]


@figure("f1-04-prob-which-tangent", size=(FULL, 1.75), kind="graph",
        alt="Four panels, each with a curve and a straight line through a point P. (a) An S-shaped curve and a line that is "
            "steeper than the curve at P. (b) A wavy curve and a level line that touches it in its valley P and cuts it again "
            "far to the right. (c) A hill and a line that cuts it at P and at a second point nearby. (d) The S-shaped curve "
            "and a line that has its direction at P and goes through it.")
def prob_which_tangent(c):
    for i, (name, fn, at, slope) in enumerate(PANELS):
        f = ph.Frame(c, (0, 4), (0, 4.2), box=(5.3 * i, 0, 5.3 * i + 4.5, 4.7))
        f.axes("", "", "", "", xticks=(), yticks=(), over=0.2)
        c.text((5.3 * i, 5.6), name, pos="right", gap=0)
        xs = [0.1 + 0.02 * k for k in range(191)]
        c.curve([f(x, fn(x)) for x in xs if 0 <= fn(x) <= 4.15], color=AIR, width=1.7)
        y = fn(at)
        inside = [x for x in xs if 0.1 <= y + slope * (x - at) <= 4.1]
        c.segment(f(inside[0], y + slope * (inside[0] - at)), f(inside[-1], y + slope * (inside[-1] - at)), color=SLOPE, width=1.2)
        c.points([f(at, y)], color="ink", r=2.8)
        c.label(f(at, y), r"\mathrm{P}", pos=("below right", "below", "above left", "below right")[i], color="ink")
