"""P1, Chapter 13, fig:gas-hits-make-a-line. The pressure of one box, read for 10 ps, 100 ps, 1 ns and 10 ns. Simulated: the
hits come at random with the mean rate of the box, and the speed toward the wall follows the law of Maxwell for hits."""

import math

import numpy as np
from _p1_13 import AIR
from _p1_13_box import BAR, DEEP, L0, H, M, N, R

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

WINDOWS = ((10, "10 ps"), (100, "100 ps"), (1000, "1 ns"), (10000, "10 ns"))
S = math.sqrt(R * 300 / M)                              # nm/ps, the spread of the speed in one direction
RATE = N / L0 * S / math.sqrt(2 * math.pi)              # hits in 1 ps on the wall of the small box
AREA = H * DEEP


def readings(window, rng, count=40):
    """The pressure in bar, `count` times: the push of all hits in the time `window`, over the time and the area."""
    n = rng.poisson(RATE * window, count)
    return np.array([2 * M * S * np.sqrt(-2 * np.log1p(-rng.random(k))).sum() for k in n]) / window / AREA * BAR


RNG = np.random.default_rng(1662)
DATA = [readings(w, RNG) for w, _ in WINDOWS]
LAW = N * R * 300 / (L0 * AREA) * BAR
assert abs(LAW - 1) < 0.001 and abs(DATA[3].mean() / LAW - 1) < 0.02
for (w, _), y in zip(WINDOWS, DATA, strict=True):       # the spread of a sum of random hits
    assert abs(y.std(ddof=1) / (LAW * math.sqrt(4 / math.pi / (RATE * w))) - 1) < 0.35


@figure("p1-13-hits-make-a-line", size=(FULL, 2.6), kind="graph",
        alt="Four groups of 40 simulated readings of the pressure of one box. Read for 10 picoseconds, the readings jump "
            "between 0 and more than 2 bar. For 100 picoseconds and 1 nanosecond they jump less. For 10 nanoseconds they "
            "lie on a line at 1 bar.")
def hits_make_a_line(c):
    top = 4 if DATA[0].max() < 4 else 5
    f = ph.Frame(c, (0, 180), (0, top), box=(0, 0, 13, 4.6))
    f.axes("", "p", "", "bar", [], list(range(top + 1)), grid=False)
    c.segment(f(0, 1), f(180, 1), color="muted", width=0.6, dash="dashed")
    for k, ((_, name), y) in enumerate(zip(WINDOWS, DATA, strict=True)):
        x = [45 * k + 3 + i for i in range(len(y))]
        c.path(f.pts(x, y), color=AIR, width=0.5)
        for p in f.pts(x, y):
            c.point(p, color=AIR, r=0.9)
        c.text(f(45 * k + 22.5, -0.11 * top), name)
    c.text(f(90, -0.25 * top), "time of one reading", size="footnotesize")
