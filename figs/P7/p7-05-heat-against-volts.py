"""P7, Chapter 5, fig:nst-heat-against-volts. The part of a crowd that climbs a step by heat."""

import math

from _p7 import page
from _p7_05 import G, TEN, graph, say

from chb.figlib import FULL, MARK, figure

assert round(math.e, 1) == 2.7 and round(math.exp(-TEN / G), 6) == 0.1


@figure("p7-05-heat-against-volts", size=(FULL, 2.6), kind="graph",
        alt="A falling curve: the part of single charges that climb a step, against the height of the step from 0 to 130 millivolts. It starts at 1. Dots mark 1 of 2.7 at 25.7 "
            "millivolts, 1 of 10 at 59.2 and 1 of 100 at 118.")
def climb(c):
    page(c, FULL, 2.6)
    f = graph(c, (0, 130), (0, 1), (1.5, 1.25, 12.2, 5.7), (0, 25, 50, 75, 100, 125), (0, 0.25, 0.5, 0.75, 1), "height of the step, mV", "part that climbs it")
    f.curve(lambda v: math.exp(-v / G), 0, 130, width=1.8)
    for v, words in ((G, "25.7 mV: one of 2.7"), (TEN, "59.2 mV: one of ten"), (2 * TEN, "118 mV: one of a hundred")):
        y = math.exp(-v / G)
        c.segment(f(v, 0), f(v, y), width=0.7, dash="dashed", color="muted")
        c.circle(f(v, y), 0.09, color="accent", fill="accent", layer=MARK)
        if v < 100:
            say(c, f(v, y + 0.03), words, pos="right", gap=5)
        else:
            c.segment(f(v - 10, y + 0.17), f(v, y + 0.03), width=0.7, color="muted")
            say(c, f(v - 10, y + 0.22), words, pos="center", gap=0)
