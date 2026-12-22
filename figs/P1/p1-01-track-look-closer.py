"""P1, Chapter 1, fig:ato-track-look-closer. One simulated walk in a plane, marked seldom and marked a hundred times as often.

The walk has 100 kicks between two marks, with the spread that gives a typical distance of 6 um for one interval of 30 s,
as in the middle track of Perrin. The moving figure is interactive/look-closer.
"""

import math

from _p1_01 import GRAIN
from _p1_01_walk import INTERVALS, KICKS, plane_walk

from chb.figlib import FULL, figure

WALK = plane_walk()
SEEN = WALK[::KICKS]
LONG = sum(math.dist(p, q) for p, q in zip(WALK, WALK[1:]))
SHORT = sum(math.dist(p, q) for p, q in zip(SEEN, SEEN[1:]))
assert len(SEEN) == INTERVALS + 1 and f"{SHORT:.0f} {LONG:.0f}" == "45 426"   # um: the seen way grows with each closer look


@figure("p1-01-track-look-closer", size=(FULL, 2.4), panels=2, kind="graph",
        alt="Left, nine dots joined by eight straight lines. Right, the same nine dots, and between them a tangled line with "
            "a hundred small pieces for each straight line of the left picture.")
def look_closer(a, b):
    xs, ys = [p[0] for p in WALK], [p[1] for p in WALK]
    for c in (a, b):
        c.view(min(xs) - 1, max(xs) + 1, min(ys) - 2.6, max(ys) + 1)
        c.segment((min(xs), min(ys) - 1.8), (min(xs) + 5, min(ys) - 1.8), width=1.6)
        c.text((min(xs) + 5.5, min(ys) - 1.8), "5 µm", pos="right")
    a.path(SEEN, width=1.1)
    b.path(WALK, width=0.55, color="muted")
    for c in (a, b):
        for p in SEEN:
            c.point(p, r=2.6, color=GRAIN)
    a.caption = "a mark every 30 s"
    b.caption = "a mark every 0.3 s"
