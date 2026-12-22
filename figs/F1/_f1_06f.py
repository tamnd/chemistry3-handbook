"""Shared by the problem figures of F1, Chapter 6: a cylinder with a piston, and three ways down from 2.5 bar and 10 L to 20 L."""

import math

from chb.figlib import tint

GAS = "#8FB8D6"


def cylinder(c, x, y, h, w=0.62, top=3.6):
    """A cylinder with the middle of its foot at (x, y). The gas is h high, and the piston lies on it."""
    c.polygon([(x - w, y), (x + w, y), (x + w, y + h), (x - w, y + h)], fill=tint(GAS, 0.5), color="none", width=0)
    c.path([(x - w, y + top), (x - w, y), (x + w, y), (x + w, y + top)], width=1.0)
    c.polygon([(x - w + 0.03, y + h), (x + w - 0.03, y + h), (x + w - 0.03, y + h + 0.24), (x - w + 0.03, y + h + 0.24)], fill="muted", color="ink", width=0.6)


# The pressures in bar over the volume in litres. A falls like the power -5/3, B like 1/V, and C is a straight line to the end of B.
DOWN = {"A": lambda v: 2.5 * (10 / v) ** (5 / 3), "B": lambda v: 25 / v, "C": lambda v: 2.5 - 0.125 * (v - 10)}


def area(f, a, b, n=4000):
    h = (b - a) / n
    return h * sum(f(a + h * (i + 0.5)) for i in range(n))


WORK_DOWN = {k: 100 * area(f, 10, 20) for k, f in DOWN.items()}                  # J
assert {k: round(w) for k, w in WORK_DOWN.items()} == {"A": 1388, "B": 1733, "C": 1875}
assert math.isclose(WORK_DOWN["B"], 2500 * math.log(2), rel_tol=1e-6)
assert [round(DOWN["A"](v), 3) for v in (12.5, 15, 17.5, 20)] == [1.724, 1.272, 0.984, 0.787]
