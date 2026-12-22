"""F1, Chapter 4, fig:slo-tablet-data. The loss of three simulated tablets, at three temperatures.

The still picture of interactive/tablet-slope.
"""

import math

from _f1_04 import AIR, LOST, SLOPE, TABLET, THIRD, tablet_k

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

HUES = {10: AIR, 22: THIRD, 34: SLOPE}


@figure("f1-04-tablet-data", size=(FULL, 3.2), kind="graph",
        alt="A computed example. The mass lost in grams against the time from 0 to 240 seconds, for water of 34, 22 and 10 "
            "degrees Celsius. All three curves rise steeply at first and bend toward 0.5 grams. The warm run is there after "
            "about 80 seconds, the cold run has not arrived after 240 seconds. A short line touches each curve at 0.25 "
            "grams: the steepest is the warm one.")
def tablet_data(c):
    f = ph.Frame(c, (0, 240), (0, 0.56), box=(0, 0, 14, 7.4))
    f.axes("", "", "", "", xticks=(0, 60, 120, 180, 240), yticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5),
           yticklabels=("0", "0.1", "0.2", "0.3", "0.4", "0.5"), over=0.3)
    c.segment(f(0, LOST), f(240, LOST), color="muted", width=0.8, dash="dashed")
    for celsius, run in TABLET.items():
        hue, k = HUES[celsius], tablet_k(celsius)
        c.curve(f.fn(lambda t, k=k: LOST * (1 - math.exp(-k * t)), 0, 240), color=hue, width=0.9)
        for t, m in run.items():
            if t <= 240:
                c.point(f(t, m), color=hue, r=1.3)
        half, slope = math.log(2) / k, k * LOST / 2
        w = 0.085 / slope                              # each tangent goes 0.085 g up and down
        c.segment(f(half - w, LOST / 2 - 0.085), f(half + w, LOST / 2 + 0.085), color=hue, width=2.4)
    c.text(f(37, 0.515), "34 °C", pos="above", color=HUES[34], gap=2)
    c.text(f(66, 0.355), "22 °C", pos="right", color=HUES[22], gap=2)
    c.text(f(112, 0.335), "10 °C", pos="right", color=HUES[10], gap=2)
    c.text(f(240, 0.515), "the end, 0.50 g", pos="above left", color="muted", gap=2)
    c.text((0.1, 8.0), "mass lost (g)", pos="right", gap=0)
    c.text((14, -1.25), "time (s)", pos="left", gap=0)
