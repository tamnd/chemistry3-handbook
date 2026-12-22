"""P1, Chapter 13, fig:gas-problem-grains. Perrin's count of grains at four heights in a drop of water (perrin1913, pp. 147-148)."""

import math

import numpy as np
from _p1_13 import AIR, PUSH

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import physics as ph

HEIGHT, COUNT = np.array([5, 35, 65, 95]), np.array([100, 47, 22.6, 12])          # micrometres; relative numbers
LINE = ph.linear_fit(HEIGHT, np.log(COUNT))
FALL = -LINE.slope                                      # 1/micrometre
assert abs(math.log(100 / 12) / 90 / FALL - 1) < 0.01 and 29 < math.log(2) / FALL < 30


@figure("p1-13-problem-grains", size=(FULL, 2.6), panels=2, ratios=(1, 1.3), kind="graph",
        alt="Left: a cell of water 100 micrometres high with many yellow grains at the bottom and few at the top; the places "
            "are simulated. Right: bars with the counts at four heights: 100 at 5 micrometres, 47 at 35, 22.6 at 65 and 12 at 95.")
def grains(c, d):
    rng = np.random.default_rng(1908)
    c.polygon([(0, 0), (70, 0), (70, 100), (0, 100)], color=None, fill=tint(AIR, 0.92), layer=BACK)
    c.path([(0, 100), (0, 0), (70, 0), (70, 100)], width=1.0)
    u = (np.arange(170) + rng.uniform(0, 1, 170)) / 170
    for a, q in zip(rng.uniform(1.5, 68.5, 170), u, strict=True):
        h = -math.log(1 - q * (1 - math.exp(-FALL * 97))) / FALL + 1.5
        c.circle((float(a), float(h)), 0.95, color=PUSH, fill=PUSH, width=0.2)
    for h in HEIGHT:
        c.segment((-4, h), (0, h), width=0.7)
        c.text((-5, h), f"{h} µm", pos="left")
    c.text((35, -8), "simulated places", size="footnotesize", pos="center")
    c.view(-24, 72, -13, 104)
    for h, n in zip(HEIGHT, COUNT, strict=True):
        d.polygon([(0, h - 6), (n, h - 6), (n, h + 6), (0, h + 6)], color=PUSH, fill=tint(PUSH, 0.6), width=0.9)
        d.text((n + 3, h), f"{n:g}", pos="right")
        d.text((-3, h), f"{h} µm", pos="left")
    d.segment((0, -4), (0, 104), width=0.8)
    d.text((50, -8), "grains counted, for 100 in the lowest layer", size="footnotesize", pos="center")
    d.view(-24, 122, -13, 104)
