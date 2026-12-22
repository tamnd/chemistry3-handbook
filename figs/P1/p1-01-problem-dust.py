"""P1, Chapter 1, fig:ato-problem-dust. How far a droplet of water in air falls in one second, and how far the hits move it.

Fall: the law of Stokes. Hits: the root of 4Dt with D from the law of Einstein, on a plane. 293 K, the viscosity of the
air 1.8e-5 Pa s, and the density of water. The slip of very small droplets is left out; with it the crossing moves by less
than a tenth of a micrometre.
"""

import math

from _p1_01 import GRAIN, KB, MARK

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

ETA, T, RHO = 1.8e-5, 293.15, 1000.0


def hits(d):
    return math.sqrt(4 * KB * T / (6 * math.pi * ETA * d / 2 * 1e-6)) * 1e6


def fall(d):
    return 2 * (d / 2 * 1e-6) ** 2 * RHO * 9.81 / (9 * ETA) * 1e6


CROSS = next(d / 1000 for d in range(100, 3000) if fall(d / 1000) > hits(d / 1000))
assert 0.6 < CROSS < 0.7 and 2.9 < hits(10) < 3.2 and 2900 < fall(10) < 3100


@figure("p1-01-problem-dust", size=(WIDE, 2.9), aspect="auto", kind="graph",
        alt="A graph with equal factors on both axes. Across, the width of a droplet from 0.1 to 10 micrometres. Upwards, the "
            "distance in one second from 0.1 to 10000 micrometres. The line of the fall rises steeply from 0.3 to 3000. "
            "The line of the hits sinks slowly from 31 to 3. They cross near 0.6 micrometres.")
def dust(c):
    f = ph.Frame(c, (-1, 1), (-1, 4))
    f.axes(r"\text{width}", r"\text{in 1 s}", "µm", "µm", xticks=(-1, -0.5229, 0, 0.4771, 1),
           xticklabels=["0.1", "0.3", "1", "3", "10"], yticks=(-1, 0, 1, 2, 3, 4),
           yticklabels=["0.1", "1", "10", "100", "1000", "10,000"], over=(0.1, 0.25))
    f.curve(lambda x: math.log10(fall(10 ** x)), -1, 1, color=GRAIN)
    f.curve(lambda x: math.log10(hits(10 ** x)), -1, 1, color=MARK)
    c.text((0.42, 2.75), "falls", pos="left", color=GRAIN)
    c.text((0.74, 0.27), "moved by hits", color=MARK)
