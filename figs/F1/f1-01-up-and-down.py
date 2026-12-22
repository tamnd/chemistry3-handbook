"""F1, Chapter 1, fig:uni-up-and-down. D, the viscosity and the length k_B T/(viscosity D) of water, each divided by its value at 0 °C."""

import math

from _f1_01 import DIFFUSION, NUMBER, UNIT, WHOLE, viscosity
from _f1_01b import hidden_length

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROWS = [(t, d / DIFFUSION[0], viscosity(t) / viscosity(0), hidden_length(t, d) / hidden_length(0, DIFFUSION[0])) for t, d in DIFFUSION.items()]
assert [round(v, 2) for v in ROWS[-1][1:]] == [7.63, 0.16, 1.14] and round(1 / ROWS[-1][2], 1) == 6.4


@figure("f1-01-up-and-down", size=(FULL, 3.1), kind="graph",
        alt="A graph over the temperature from 0 to 100 degrees Celsius. The vertical axis is logarithmic and goes from one eighth to eight. All "
            "three rows of points begin at one. The diffusion coefficient goes up to 7.6. The viscosity goes down to 0.16. The length "
            "stays near one and ends at 1.14.")
def up_and_down(c):
    c.fixed = 1.0
    f = ph.Frame(c, (0, 100), (-3.2, 3.2), box=(0, 0, 10.6, 5.6))
    f.axes("", "", xticks=range(0, 101, 20), yticks=[])
    for p, words in zip(range(-3, 4), ("1/8", "1/4", "1/2", "1", "2", "4", "8"), strict=True):
        x, y = f(0, p)
        c.segment((x, y), f(100, p), color="light", width=0.7)
        c.text((x - 0.2, y), words, pos="left", gap=0)
    c.text((10.95, 0), r"$t/\text{°C}$", pos="right", gap=0)
    c.text((0.15, 6.0), "times the value at 0 °C", pos="right", gap=0)
    for i, colour in ((1, NUMBER), (2, UNIT), (3, WHOLE)):
        c.path([f(r[0], math.log2(r[i])) for r in ROWS], color=colour, width=1.3)
        for r in ROWS:
            c.circle(f(r[0], math.log2(r[i])), 0.09, fill=colour, color="none")
    for at, words, colour in (((52, 2.45), "the diffusion coefficient $D$", NUMBER), ((52, -1.0), r"the viscosity $\eta$", UNIT),
                              ((52, 0.42), r"the length $k_\mathrm{B}T/(\eta D)$", WHOLE)):
        c.text(f(*at), words, pos="left" if at[1] > 2 else "right", gap=0, color=colour)
