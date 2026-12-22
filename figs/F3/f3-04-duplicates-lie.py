"""F3, Chapter 4, fig:tru-duplicates-lie. Differences of simulated pairs: one after the other, and a week apart."""

from math import sqrt

import numpy as np
from _f3_04 import LATER, READ

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

MORNING, DAY, N = 0.016, 0.073, 20
_rng = np.random.default_rng(11)
NEAR = _rng.normal(0, MORNING, N) - _rng.normal(0, MORNING, N)
FAR = NEAR + _rng.normal(0, DAY, N) - _rng.normal(0, DAY, N)


def from_pairs(d):
    return sqrt(float((d * d).sum()) / (2 * len(d)))


# The scatter from the pairs against the exact one, within three times its own uncertainty.
for _d, _s in ((NEAR, MORNING), (FAR, sqrt(MORNING**2 + DAY**2))):
    assert abs(from_pairs(_d) / _s - 1) < 3 / sqrt(2 * N)


@figure("f3-04-duplicates-lie", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Two panels with the differences of 20 pairs. One after the other: all short bars close to zero. A week apart: long bars up "
            "and down, many of them five times as long.")
def duplicates_lie(c):
    f = ph.Frame(c, (-3, 50), (-0.27, 0.27))
    for x0, d, title, colour in ((0, NEAR, "one after the other", READ), (27, FAR, "a week apart", LATER)):
        c.segment(f(x0, -0.25), f(x0, 0.25), width=0.6)
        for k in (-0.2, -0.1, 0, 0.1, 0.2):
            c.segment(f(x0, k), f(x0 - 0.3, k), width=0.6)
            c.text(f(x0 - 0.7, k), f"{k:+.1f}".replace("-", "\u2212") if k else "0", size="footnotesize", pos="left", gap=0)
        c.segment(f(x0, 0), f(x0 + 21, 0), width=0.6)
        for i, y in enumerate(d):
            c.segment(f(x0 + 1 + i, 0), f(x0 + 1 + i, float(y)), color=colour, width=2.4)
        c.text(f(x0 + 10.5, 0.285), title, pos="center", color=colour)
        c.label(f(x0 + 10.5, -0.29), f"s = {from_pairs(d):.3f}", pos="center", color=colour)
    c.text(f(-3, 0.345), "first minus second, in g/L", pos="right", gap=0)
