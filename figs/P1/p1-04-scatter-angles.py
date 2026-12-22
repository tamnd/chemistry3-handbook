"""P1, Chapter 4, fig:nuc-scatter-angles. The formulas for the two atoms, and the flashes behind gold of geiger1913,
Table II, multiplied by one number, because the paper gives them for a foil and a time of its own."""

import math

from _p1_04 import FLASHES, FOIL, METAL, NEAR, POS, SPREAD, under

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl


def point(angle):
    """The formula of Rutherford: the part of the particles for each unit of solid angle."""
    return FOIL * (NEAR / 1000 / 4) ** 2 / math.sin(math.radians(angle / 2)) ** 4


def fat(angle):
    """Many small turns in directions at random: a bell curve in the plane, with the mean square SPREAD^2."""
    s = math.radians(SPREAD)
    return math.exp(-((angle / SPREAD) ** 2)) / (math.pi * s * s)


P = [(a, point(a)) for a in range(10, 181, 2)]
F = [(0.02 * i, fat(0.02 * i)) for i in range(51)]
# one in 61,600 beyond 90 degrees, and all particles of the fat ball inside 2 degrees
rings = [(90.05 + 0.1 * i, 2 * math.pi * math.sin(math.radians(90.05 + 0.1 * i)) * math.radians(0.1)) for i in range(900)]
assert round(1 / sum(point(a) * w for a, w in rings), -2) == 61600
small = [(0.001 * i + 0.0005, 2 * math.pi * math.radians(0.001 * i + 0.0005) * math.radians(0.001)) for i in range(2000)]
assert abs(sum(fat(a) * w for a, w in small) - 1) < 1e-4
# the number that brings the counts on the curve: the mean of the logarithms at the eleven angles
K = math.exp(sum(math.log(point(a) / n) for a, n in FLASHES.items()) / len(FLASHES))
assert all(0.79 < K * n / point(a) < 1.27 for a, n in FLASHES.items())


@figure("p1-04-scatter-angles", size=(WIDE, 2.9), aspect="auto", kind="graph",
        alt="Part of the particles against the angle from 0 to 180 degrees, on an axis of powers of ten from ten to the minus "
            "seven to ten to the five. The ball of charge gives a narrow spike at 0 that ends at 1 degree. The point gives "
            "a curve that falls from ten to the minus two at 12 degrees to about ten to the minus six at 180. Eleven "
            "measured counts of 1913, from 15 to 150 degrees, lie along this curve.")
def scatter_angles(c):
    pl.plot_frame(c, 0, 180, -7, 5, x="", y="", xticks=(0, 30, 60, 90, 120, 150, 180), yticks=())
    for k in range(-6, 5, 2):
        c.segment((0, k), (180, k), color="light", width=0.4)
        c.label((0, k), f"10^{{{k}}}", pos="left", gap=4, size="footnotesize")
    c.path([(x, math.log10(y)) for x, y in P], color=POS, width=1.4)
    c.path([(x, math.log10(y)) for x, y in F if y > 1e-7], color=METAL, width=1.8)
    c.points([(a, math.log10(K * n)) for a, n in FLASHES.items()], color="ink", r=2.0)
    c.text((2, 3.2), "ball as large as the atom", pos="right", gap=3, color=METAL)
    c.text((40, -2.6), "point, formula of Rutherford", pos="right", gap=3, color=POS)
    c.text((97, -4.4), "flashes counted in 1913", pos="right", gap=3)
    c.text((0, 5), "part of all particles for each unit of solid angle", pos="above right", gap=3)
    under(c, 90, -7, "angle from the straight path, in degrees")
