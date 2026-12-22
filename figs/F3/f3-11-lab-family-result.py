"""F3, Chapter 11, fig:man-lab-family-result. A simulated run of the home lab: five ways with three results each."""

import math
import random

from _f3_11 import IN, KNOWN, OUT, mean, median, near, split, stdev

from chb.figlib import FULL, figure

KNOWN_DENSITY = 1.034
R = random.Random(6)
WAYS = []
for _ in range(5):
    own = R.gauss(0, 0.03)
    WAYS.append([round(KNOWN_DENSITY * (1 + own + R.gauss(0, 0.01)), 3) for _ in range(3)])
assert WAYS == [[1.031, 1.041, 1.05], [1.08, 1.063, 1.083], [1.01, 0.994, 1.015], [1.019, 1.015, 1.026], [1.06, 1.051, 1.04]]
MEANS = [mean(w) for w in WAYS]
assert [round(v, 3) for v in split(dict(enumerate(WAYS)))] == [0.010, 0.027, 0.026, 0.028]
assert near(mean(MEANS), 1.039, 3) and near(median(MEANS), 1.041, 3) and near(stdev(MEANS) / math.sqrt(5), 0.012, 3)
assert all(-1 < (m - KNOWN_DENSITY) / 0.03 < 1.4 for m in MEANS)
assert max(abs(a[0] - b[0]) for a in WAYS for b in WAYS) < 2.8 * 0.0279


@figure("f3-11-lab-family-result", size=(FULL, 2.4), kind="graph",
        alt="Five rows of three dots on an axis from 0.98 to 1.10. The rows lie at different places: way 3 near 1.006 and way 2 near 1.075. A diamond with "
            "a bar at the bottom stands at 1.039, close to the green line of 1.034.")
def lab_family_result(c):
    def x(v):
        return 0.7 + 5.4 * (v - 0.98) / 0.12
    c.segment((x(KNOWN_DENSITY), 0), (x(KNOWN_DENSITY), 2.15), color=KNOWN, width=1.2)
    c.text((x(KNOWN_DENSITY), 2.15), "known, 1.034", pos="above", color=KNOWN)
    c.segment((x(0.98), 0), (x(1.10), 0), width=0.6)
    for t in (0.98, 1.00, 1.02, 1.04, 1.06, 1.08, 1.10):
        c.tick((x(t), 0))
        c.label((x(t), 0), f"{t:.2f}", pos="below", size="footnotesize", tick=True, gap=3)
    c.text((x(1.04), -0.44), "density, g/mL", pos="center")
    for k, w in enumerate(WAYS):
        y = 1.98 - 0.33 * k
        c.text((x(0.98), y), f"way {k + 1}", pos="left", gap=6)
        c.segment((x(mean(w)), y - 0.11), (x(mean(w)), y + 0.11), color=OUT, width=1.6)
        for v in w:
            c.point((x(v), y), color=IN, r=2.8)
    y, m, u = 0.28, mean(MEANS), stdev(MEANS) / math.sqrt(5)
    c.segment((x(m - u), y), (x(m + u), y), width=1.6)
    c.polygon([(x(m) - 0.09, y), (x(m), y + 0.1), (x(m) + 0.09, y), (x(m), y - 0.1)], fill="ink", color="ink", width=0.4)
    c.text((x(0.98), y), "mean", pos="left", gap=6)
