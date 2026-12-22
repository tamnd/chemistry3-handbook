"""F1, Chapter 1, fig:uni-lost-thousand. ln D of water against 10³ K/T, and the slope between 20 and 40 °C."""

import math

from _f1_01 import DIFFUSION, NUMBER, UNIT, WHOLE, R

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def x(t):
    return 1000 / (t + 273.15)


SLOPE = (math.log(DIFFUSION[40]) - math.log(DIFFUSION[20])) / (x(40) - x(20))
assert round(SLOPE, 2) == -2.16 and round(-SLOPE * R, 1) == 18.0


@figure("f1-01-lost-thousand", size=(FULL, 3.1), kind="graph",
        alt="A graph of the logarithm of D over ten to the minus 9 square metres per second against 1000 kelvin over T from 2.6 to 3.7. Twelve "
            "points fall from the upper left, 100 degrees Celsius, to the lower right, 0 degrees. A straight line goes through the points of 20 "
            "and 40 degrees. The points at both ends lie below it. The slope of the line is marked as minus 2.16.")
def lost_thousand(c):
    c.fixed = 1.0
    f = ph.Frame(c, (2.6, 3.7), (0, 2.5), box=(0, 0, 10.2, 5.6))
    f.axes("", "", xticks=[2.6, 2.8, 3.0, 3.2, 3.4, 3.6], yticks=[0, 0.5, 1, 1.5, 2, 2.5])
    c.text((10.55, 0), r"$10^3\,\mathrm{K}/T$", pos="right", gap=0)
    c.text((0.15, 6.05), r"$\ln\,[D/(10^{-9}\,\mathrm{m^2/s})]$", pos="right", gap=0)
    base = math.log(DIFFUSION[20])
    line = lambda u: base + SLOPE * (u - x(20))                       # noqa: E731
    assert line(x(100)) > math.log(DIFFUSION[100]) and line(x(0)) > math.log(DIFFUSION[0])
    f.curve(line, 2.63, 3.69, color=WHOLE)
    for t, d in DIFFUSION.items():
        c.circle(f(x(t), math.log(d)), 0.11, fill=UNIT if t in (20, 40) else NUMBER, color="none")
    for t, pos in ((20, "below left"), (40, "below left"), (0, "left"), (100, "below")):
        c.text(f(x(t), math.log(DIFFUSION[t])), f"{t} °C", pos=pos, gap=4, color=UNIT if t in (20, 40) else NUMBER)
    c.text(f(3.1, 1.75), r"slope $-2.16$", pos="right", gap=0, color=WHOLE)
