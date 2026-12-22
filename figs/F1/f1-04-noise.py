"""F1, Chapter 4, fig:slo-noise. Simulated readings of a known curve, and their slopes for three steps."""

import math

import numpy as np
from _f1_04 import OTHER, SIGMA, SLOPE, K

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

DT = 0.5                                               # min, between two readings
TIMES = np.arange(0, 30 + DT / 2, DT)
READ = np.exp(-K * TIMES) + np.random.default_rng(1850).normal(0, SIGMA, len(TIMES))
SPANS = (1, 6, 32)                                     # steps between the two readings of a slope


def slopes(n):
    """(the middle, the slope) for each pair of readings that are n steps apart."""
    return [((TIMES[i] + TIMES[i + n]) / 2, (READ[i + n] - READ[i]) / (n * DT)) for i in range(len(TIMES) - n)]


# the scatter around the slope that the curve without errors has for the same two times
for _n in SPANS[:2]:
    _off = [s - (math.exp(-K * (t + _n * DT / 2)) - math.exp(-K * (t - _n * DT / 2))) / (_n * DT) for t, s in slopes(_n)]
    assert abs(np.std(_off) / (math.sqrt(2) * SIGMA / (_n * DT)) - 1) < 0.35
_t, _s = slopes(32)[4]
assert 0 < sum(not -0.15 <= s <= 0.03 for _, s in slopes(1)) < 10 and all(-0.15 <= s <= 0.03 for n in SPANS[1:] for _, s in slopes(n))
assert _t == 10.0 and _s < -K * math.exp(-1) - 0.002   # a long step misses the curve by its bend


@figure("f1-04-noise", size=(FULL, 2.4), kind="graph",
        alt="Three graphs of the slope of the same simulated readings against the time, each with the true slope as a line. With "
            "readings 0.5 minutes apart the points scatter wildly around the line, and some are above zero. With 3 minutes "
            "they lie close to it. With 16 minutes they are smooth, but they lie below the line everywhere.")
def noise(c):
    for i, n in enumerate(SPANS):
        f = ph.Frame(c, (0, 30), (-0.15, 0.03), box=(7.5 * i, 0, 7.5 * i + 6.2, 5.6))
        f.axes("t" if i == 2 else "", "", "min" if i == 2 else "", "", xticks=(0, 10, 20, 30), yticks=(-0.15, -0.1, -0.05, 0),
               yticklabels=("−0.15", "−0.10", "−0.05", "0") if i == 0 else [""] * 4, over=0.4)
        pts = [(t, s) for t, s in slopes(n) if -0.15 <= s <= 0.03]
        c.curve(f.fn(lambda t: -K * math.exp(-K * t), 0, 30), color=OTHER, width=1.6)
        c.points([f(t, s) for t, s in pts], color=SLOPE, r=1.5)
        c.text((7.5 * i + 0.1, 6.3), f"({'abc'[i]}) {n * DT:g} min apart", pos="right", gap=0)
    c.text((0.0, -1.6), "slope from two readings (1/min)", pos="right", gap=0, color=SLOPE)
    c.text((9.6, -1.6), "true slope", pos="right", gap=0, color=OTHER)
