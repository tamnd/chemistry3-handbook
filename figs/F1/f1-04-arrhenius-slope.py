"""F1, Chapter 4, fig:slo-arrhenius-slope. A rate constant against the temperature, and its logarithm, with two tangents."""

import math

from _f1_04 import AIR, PER_K, SLOPE, rise

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

assert round(1 + 10 * PER_K, 2) == 1.68


@figure("f1-04-arrhenius-slope", size=(FULL, 2.6), kind="graph",
        alt="Two graphs against the temperature from 15 to 45 degrees Celsius. In the first the rate constant over its value at 25 "
            "degrees bends upward, and at 35 degrees it is 1.92 while the touching line has 1.68. In the second the "
            "logarithm of the same number is nearly a straight line and lies close to its touching line.")
def arrhenius_slope(c):
    for i, (y, line, yr, ticks, name) in enumerate((
            (lambda t: math.exp(rise(t)), lambda t: 1 + PER_K * (t - 25), (0, 4), (0, 1, 2, 3, 4), r"k/k_{25}"),
            (rise, lambda t: PER_K * (t - 25), (-1, 1.5), (-1, -0.5, 0, 0.5, 1, 1.5), r"\ln (k/k_{25})"))):
        f = ph.Frame(c, (15, 45), yr, box=(11.0 * i, 0, 11.0 * i + 8.2, 6.0))
        f.axes("", name, "", "", xticks=(15, 25, 35, 45), yticks=ticks, over=0.4)
        c.curve(f.fn(y, 15, 45), color=AIR, width=1.5)
        c.segment(f(15, line(15)), f(45, line(45)), color=SLOPE, width=1.0, dash="dashed")
        c.point(f(25, y(25)), color="ink", r=2.5)
        c.point(f(35, y(35)), color=AIR, r=2.2)
        c.point(f(35, line(35)), color=SLOPE, r=2.2)
        c.label(f(35, y(35)), f"{y(35):.2f}", pos="above left" if i == 0 else "below right", color=AIR)
        c.label(f(35, line(35)), f"{line(35):.2f}", pos="below right" if i == 0 else "above left", color=SLOPE)
    c.text((19.2, -1.3), "temperature (°C)", pos="left", gap=0)
    c.text((8.2, -1.3), "temperature (°C)", pos="left", gap=0)
