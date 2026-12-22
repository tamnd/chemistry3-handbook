"""F3, Chapter 3, fig:sca-problem-two-hills. Two bells and their sum for three distances of the means."""

import numpy as np
from _f3_03 import MEAN, READ, bell

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph


def both(x, d):
    return bell(x, -d / 2) + bell(x, d / 2)


# Two hills when the sum has a dip in the middle: not at D = 2 s, and at each D above it.
assert both(0.05, 2.0) < both(0, 2.0) and both(0.05, 2.1) > both(0, 2.1)


@figure("f3-03-problem-two-hills", size=(FULL, 2.0), panels=3, cols=3, aspect="auto", kind="graph",
        alt="Three panels. In each, two thin bell curves of the same width and a thick curve, their sum. For a distance of "
            "one s the sum is one hill. For two s it is one hill with a flat top. For three s it has two hills with a "
            "dip between them.")
def two_hills(cs):
    xs = np.linspace(-4.6, 4.6, 140)
    for c, d in zip(cs, (1, 2, 3), strict=True):
        f = ph.Frame(c, (-4.7, 4.7), (0, 0.78))
        c.segment(f(-4.7, 0), f(4.7, 0), color="ink", width=0.5)
        for sign in (-1, 1):
            c.path([f(x, bell(x, sign * d / 2)) for x in xs], color=tint(READ, 0.2), width=0.8)
        c.path([f(x, both(x, d)) for x in xs], color=MEAN, width=1.6)
        c.caption = f"$D = {d if d > 1 else ''}s$"
