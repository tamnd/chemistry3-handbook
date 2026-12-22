"""F3, Chapter 7, fig:rep-flat-or-triangle. Two beliefs about a flask of 100 mL ± 0.10 mL, and the standard uncertainty of each."""

import math

from _f3_07 import GOOD, MEAN, ruler, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

A = 0.10


def spread(height, n=20000):
    """The standard deviation of a shape between -A and A, by adding thin strips."""
    h = 2 * A / n
    xs = [-A + (i + 0.5) * h for i in range(n)]
    area = sum(height(x) for x in xs)
    return math.sqrt(sum(height(x) * x * x for x in xs) / area)


SHAPES = [("each volume equally likely", lambda x: 1.0, "0.058"), ("more flasks near the middle", lambda x: 2 * (1 - abs(x) / A), "0.041")]
assert [f"{spread(f):.3f}" for _, f, _ in SHAPES] == ["0.058", "0.041"]
assert abs(spread(SHAPES[0][1]) - A / math.sqrt(3)) < 1e-6 and abs(spread(SHAPES[1][1]) - A / math.sqrt(6)) < 1e-6


@figure("f3-07-flat-or-triangle", size=(FULL, 1.9), aspect="auto", panels=2, cols=2, kind="graph",
        alt="Two shapes over the same scale, from 99.90 to 100.10 mL. On the left a flat box, with the middle part of 0.058 mL to each side "
            "coloured. On the right a triangle with its top at 100.00 mL, with the narrower middle part of 0.041 mL to each side coloured.")
def flat_or_triangle(cs):
    for c, (words, height, u) in zip(cs, SHAPES, strict=True):
        f = ph.Frame(c, (-0.13, 0.13), (0, 2.1))
        w = float(u)
        xs = [-A + k * A / 50 for k in range(101)]
        mid = [-w + k * w / 50 for k in range(101)]
        c.polygon([f(-w, 0), *[f(x, height(x)) for x in mid], f(w, 0)], fill=tint(MEAN, 0.62), width=0)
        c.path([f(-A, 0), *[f(x, height(x)) for x in xs], f(A, 0)], color=GOOD, width=1.2)
        ruler(c, f, [-A, 0, A], ["99.90", "100.00", "100.10"])
        c.segment(tuple(f(-w, 0)), tuple(f(w, 0)), color=MEAN, width=2.4)
        c.text(f(0, 2.35), words, pos="center", gap=0)
        c.text(f(0, 0.42), f"± {u} mL", pos="center", gap=0)
