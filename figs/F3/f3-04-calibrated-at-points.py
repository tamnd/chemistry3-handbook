"""F3, Chapter 4, fig:tru-calibrated-at-points. The error of a thermometer, checked at three points. Made up."""

import math

from _f3_04 import LATER, MEAN, READ

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

CHECKED = {0: 0.0, 50: 0.3, 100: 0.1}                  # the error at the three points, in degrees
DRIFT = 0.25                                           # by how much it has moved a year later


def certificate(t):
    """The straight lines between the checked points."""
    a = 0 if t < 50 else 50
    return CHECKED[a] + (CHECKED[a + 50] - CHECKED[a]) * (t - a) / 50


def real(t):
    return 0.011 * t - 0.0001 * t * t + 0.25 * math.sin(math.pi * t / 50)


assert all(abs(real(t) - e) < 1e-9 for t, e in CHECKED.items())
assert round(real(25) - certificate(25), 1) == 0.3 and round(certificate(75) - real(75), 1) == 0.2


@figure("f3-04-calibrated-at-points", size=(WIDE, 2.2), aspect="auto", kind="graph",
        alt="The error of a thermometer in degrees against the temperature from 0 to 100. Three dots at 0, 50 and 100 are "
            "joined by dashed straight lines. A solid curve goes through the three dots too, but at 25 it is 0.3 degrees "
            "above the straight line and at 75 it is 0.2 below it. A second curve, one year later, has the same shape and is "
            "a quarter of a degree higher, so it misses the dots.")
def calibrated_at_points(c):
    f = ph.Frame(c, (0, 104), (-0.3, 0.9))
    f.axes("", "", over=(0, 0), xticks=[0, 25, 50, 75, 100], yticks=[0, 0.4, 0.8], yticklabels=["0", "0.4", "0.8"])
    c.text(f(0, 1.0), "display minus true, in degrees", pos="right", gap=0)
    c.text(f(52, -0.58), "temperature, in degrees Celsius", pos="center")
    pts = range(101)
    c.path([f(t, real(t) + DRIFT) for t in pts], color=LATER, width=1.2)
    c.path([f(t, real(t)) for t in pts], color=READ, width=1.4)
    c.path([f(t, CHECKED[t]) for t in CHECKED], color=MEAN, width=1.0, dash="dashed")
    for t, e in CHECKED.items():
        c.point(f(t, e), color=MEAN, r=3.0)
    c.text(f(43, 0.78), "one year later", pos="right", gap=0, color=LATER)
    c.text(f(84, -0.12), "on the day", pos="right", gap=0, color=READ)
