"""F1, Chapter 1, fig:uni-still-water. A marked molecule of water, as a walk by chance with the diffusion coefficient of 25 °C.

Each step is 0.30 nm in a random direction of the plane. For a walk in a plane the mean square of the way is 4 D t, so 10 steps
take 0.1 ns and 100 steps 1 ns.
"""

import math

import numpy as np
from _f1_01 import D25, UNIT, WATER

from chb.figlib import FULL, figure

STEP = 0.30e-9
TIME = STEP ** 2 / (4 * D25)                       # the time of one step
assert round(TIME * 10 * 1e9, 1) == 0.1 and round(TIME * 100 * 1e9, 1) == 1.0
WIDE_NM, HIGH_NM = 6.0, 5.0


def crowd(rng):
    """Places of the molecules that are not marked, none closer than 0.25 nm to another one."""
    points = []
    for p in rng.uniform((0.1, 0.1), (WIDE_NM - 0.1, HIGH_NM - 0.1), size=(9000, 2)):
        if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 0.0625 for q in points):
            points.append(p)
    return points


@figure("f1-01-still-water", size=(FULL, 2.1), panels=3, kind="particles",
        alt="Three boxes of six by five nanometres, full of pale molecules of water. One molecule is marked red. At the start it is a "
            "little right of the middle. After 0.1 nanoseconds its path has a few short bends and it is still close by. After one nanosecond the "
            "path is a tangle, and the molecule has got almost three nanometres away.")
def still_water(*panels):
    rng = np.random.default_rng(26)
    angles = np.random.default_rng(4).uniform(0, 2 * math.pi, 100)
    walk = np.vstack([[0, 0], np.cumsum(0.30 * np.column_stack([np.cos(angles), np.sin(angles)]), axis=0)]) + (3.9, 3.0)
    assert 0.2 < walk[:, 0].min() and walk[:, 0].max() < WIDE_NM - 0.2 and 0.2 < walk[:, 1].min() and walk[:, 1].max() < HIGH_NM - 0.2
    for c, n, words in zip(panels, (0, 10, 100), ("start", "after 0.1 ns", "after 1 ns"), strict=True):
        c.fixed = 0.66
        c.polygon([(0, 0), (WIDE_NM, 0), (WIDE_NM, HIGH_NM), (0, HIGH_NM)], fill=WATER, color="muted", width=0.8)
        for p in crowd(rng):
            if math.dist(p, walk[n]) > 0.26:
                c.circle(tuple(p), 0.105, fill="#A9C6DC", color="none", width=0)
        if n:
            c.path([tuple(p) for p in walk[:n + 1]], color=UNIT, width=0.9)
            c.circle(tuple(walk[0]), 0.13, fill="white", color=UNIT, width=0.9)
        c.circle(tuple(walk[n]), 0.17, fill=UNIT, color="ink", width=0.6)
        c.text((0, 5.55), words, pos="right", gap=0)
        c.segment((4.8, -0.35), (5.8, -0.35), color="ink", width=1.4)
        c.text((4.65, -0.38), "1 nm", pos="left", gap=0)
