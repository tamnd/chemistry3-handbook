"""F1, Chapter 4, fig:slo-water-density. The density of water near its top, and the slopes that go through zero there."""

import numpy as np
from _f1_04 import AIR, DENSITY, SLOPE, THIRD, TOP, WARMTH, WATER_SLOPES

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CURVE = np.polynomial.Polynomial.fit(WARMTH, DENSITY - 999, 5)     # a smooth line for the eye, through the ten readings
assert max(abs(CURVE(WARMTH) - (DENSITY - 999))) < 1e-4


@figure("f1-04-water-density", size=(FULL, 2.6), kind="graph",
        alt="(a) The density of water from 1 to 10 degrees Celsius: it rises, has a flat top near 4 degrees, and falls. "
            "(b) The slopes between neighbours lie nearly on a straight line that falls. They are positive below 4 degrees "
            "and negative above, and the line crosses zero at 3.98 degrees.")
def water_density(c):
    f = ph.Frame(c, (0, 10), (0.65, 1.0), box=(0, 0, 8.6, 5.8))
    f.axes("", "", "", "", xticks=range(0, 11, 2), yticks=(0.7, 0.8, 0.9, 1.0), yticklabels=("0.7", "0.8", "0.9", "1.0"), over=0.4)
    c.curve(f.fn(CURVE, 1, 10), color=AIR, width=1.3)
    c.points(f.pts(WARMTH, DENSITY - 999), color=AIR, r=2.3)
    c.segment(f(2.2, CURVE(TOP)), f(5.8, CURVE(TOP)), color=THIRD, width=1.6)
    c.text(f(4, 0.925), "slope 0", pos="center", color=THIRD, gap=0)
    c.text((0.1, 6.75), "(a) density less 999 (kg/m³)", pos="right", gap=0)
    g = ph.Frame(c, (0, 10), (-0.09, 0.05), box=(11.8, 0, 20.4, 5.8))
    g.axes("", "", "", "", xticks=range(0, 11, 2), yticks=(-0.08, -0.04, 0, 0.04), yticklabels=("−0.08", "−0.04", "0", "0.04"),
           over=0.4)
    c.segment(g(0, 0), g(10, 0), color="ink", width=0.8)
    c.path(g.pts(WARMTH[:-1] + 0.5, WATER_SLOPES), color=SLOPE, width=1.0)
    c.points(g.pts(WARMTH[:-1] + 0.5, WATER_SLOPES), color=SLOPE, r=2.3)
    c.points(g.pts([TOP], [0]), color=THIRD, r=3)
    c.text(g(4.3, 0.011), "3.98 °C", pos="right", color=THIRD, gap=0)
    c.text((11.9, 6.75), "(b) slope (kg/m³ per degree)", pos="right", gap=0)
    for x in (8.6, 20.4):
        c.text((x, -1.35), "temperature (°C)", pos="left", gap=0)
