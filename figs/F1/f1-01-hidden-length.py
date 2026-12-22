"""F1, Chapter 1, fig:uni-hidden-length. The length k_B T/(viscosity D) of water between -19 and 100 °C, from two groups."""

from _f1_01 import DIFFUSION, NUMBER, UNIT
from _f1_01b import COLD, hidden_length

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

WARM = [(t, hidden_length(t, d)) for t, d in DIFFUSION.items()]
ICY = [(k - 273.15, hidden_length(k - 273.15, d)) for k, d in COLD.items()]
assert round(WARM[0][1], 2) == 1.86 and round(WARM[-1][1], 2) == 2.12 and round(ICY[0][1], 3) == 1.915


@figure("f1-01-hidden-length", size=(FULL, 2.9), kind="graph",
        alt="A graph of a length in nanometres, from 0 to 2.5, against the temperature from minus 20 to 100 degrees Celsius. Twelve points of "
            "one group rise slowly from 1.86 at 0 degrees to 2.12 at 100 degrees. Eight points of another group with error bars lie between 1.92 and "
            "2.08, five of them below 0 degrees. All points are near 2.")
def hidden(c):
    c.fixed = 1.0
    f = ph.Frame(c, (-22, 100), (0, 2.5), box=(0, 0, 10.6, 5.0))
    f.axes("", "", xticks=range(-20, 101, 20), yticks=[0, 0.5, 1, 1.5, 2, 2.5])
    c.text((10.95, 0), r"$t/\text{°C}$", pos="right", gap=0)
    c.text((0.0, 5.45), "length in nm", pos="right", gap=0)
    for t, v in ICY:
        c.segment(f(t, 0.95 * v), f(t, 1.05 * v), color=UNIT, width=1.0)
        c.circle(f(t, v), 0.09, fill=UNIT, color="none")
    for t, v in WARM:
        c.circle(f(t, v), 0.1, fill=NUMBER, color="none")
    c.text(f(45, 1.6), "Easteal and others, 1989", pos="right", gap=0, color=NUMBER)
    c.text(f(-18, 1.2), "Gillen and others, 1972", pos="right", gap=0, color=UNIT)
