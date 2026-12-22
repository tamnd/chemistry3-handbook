"""P2, Chapter 1, fig:eqp-mass-against-time. The reading of the scale against time, from the model of the chapter."""

from _p2_01 import CO2, MARK, START, reading

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

ALT = ("A graph of the reading of the scale against time, from 0 to 180 seconds. The curve starts at 300.0 g, falls "
       "steeply in the first 30 seconds, and then runs level at 295 g. An arrow marks the gap of 5 g.")


@figure("p2-01-mass-against-time", size=(WIDE, 2.3), aspect="auto", alt=ALT, kind="graph")
def mass_against_time(c):
    f = ph.Frame(c, (0, 180), (294, 301))
    f.axes("t", "m", "s", "g", xticks=range(0, 181, 30), yticks=range(294, 302), over=(7, 0.35))
    f.curve(reading, 0, 180, color=MARK, n=360)
    c.segment((0, START), (180, START), color="muted", width=0.6, dash="dashed")
    for t in (0, 10, 60, 120):
        f.point(t, reading(t), color=MARK)
    c.arrow((150, START), (150, reading(150)), color=CO2, width=1.0)
    c.text((150, 297.6), "about 5 g", pos="left", color=CO2)
    c.text((17, 298.2), "fast while it foams", pos="right")
    c.text((62, 294.6), "level when it is calm", pos="right")
