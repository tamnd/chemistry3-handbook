"""F1, Chapter 1, fig:uni-prob-axis. The logarithm of the viscosity of water against 10³ K/T, with two marked points."""

import math

from _f1_01 import NUMBER, UNIT, WHOLE, R, viscosity

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def height(x):
    """ln(η / mPa s) at the mark x of the axis 10³ K/T."""
    return math.log(1000 * viscosity(1000 / x - 273.15))


SLOPE = (height(3.5) - height(3.0)) / 0.5
assert round(height(3.0), 2) == -0.77 and round(height(3.5), 2) == 0.19 and round(SLOPE, 2) == 1.92
assert round(SLOPE * R, 1) == 16.0 and round(math.exp(height(3.0)), 3) == 0.465


@figure("f1-01-prob-axis", size=(FULL, 2.8), kind="graph",
        alt="The logarithm of the viscosity over millipascal second against 1000 kelvin over T, from 2.6 to 3.7. The curve rises from minus 1.3 "
            "at the left, 100 degrees Celsius, to 0.6 at the right, 0 degrees. Two points are marked, at 3.0 and at 3.5.")
def prob_axis(c):
    c.fixed = 1.0
    f = ph.Frame(c, (2.6, 3.7), (-1.4, 0.8), box=(0, 0, 10.0, 5.1))
    f.axes("", "", xticks=[2.6, 2.8, 3.0, 3.2, 3.4, 3.6], yticks=[-1.2, -0.8, -0.4, 0, 0.4, 0.8])
    c.text((10.35, 0), r"$10^3\,\mathrm{K}/T$", pos="right", gap=0)
    c.text((0.15, 5.5), r"$\ln\,[\eta/(\mathrm{mPa\,s})]$", pos="right", gap=0)
    for k in range(1, 22):
        y = f(2.6, -1.4 + 0.1 * k)[1]
        c.segment((0, y), (10.0, y), color="light", width=0.4)
    for k in range(1, 11):
        x = f(2.6 + 0.1 * k, 0)[0]
        c.segment((x, 0), (x, 5.1), color="light", width=0.4)
    f.curve(height, 1000 / 373.15, 1000 / 273.15, color=WHOLE)
    for x in (3.0, 3.5):
        c.circle(f(x, height(x)), 0.12, fill=UNIT, color="none")
    c.text(f(2.69, -1.02), "100 °C", pos="right", gap=0, color=NUMBER)
    c.text(f(3.6, 0.62), "0 °C", pos="left", gap=0, color=NUMBER)
