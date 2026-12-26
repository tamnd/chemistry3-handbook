"""P7, Chapter 6, fig:ent-entropy-with-temperature. An entropy from each pair of neighbours."""

import math

from _p7 import measured, page
from _p7_06 import CURVE, POINTS, ROOM, entropy, graph, say

from chb.figlib import FULL, figure

PAIRS = [(t + 2.5, entropy((POINTS[t + 5] - POINTS[t]) / 5)) for t in range(0, 60, 5)]
ERROR = entropy(0.03 * math.sqrt(2) / 5)
assert len(PAIRS) == 12 and (round(PAIRS[0][1]), round(PAIRS[-1][1])) == (-47, -79) and round(ERROR, 1) == 0.8


def line(t):
    return entropy(CURVE[1] + 2 * CURVE[2] * (t - ROOM))


assert [round(line(t)) for t in (0, 25, 60)] == [-48, -62, -81]


@figure("p7-06-entropy-with-temperature", size=(FULL, 2.8), kind="graph",
        alt="Twelve dots with short bars, the entropy of the reaction from 2.5 to 57.5 degrees Celsius. They go from -47 to -79 joules for each kelvin and mole and lie within three units of a "
            "falling straight line.")
def neighbours(c):
    page(c, FULL, 2.8)
    f = graph(c, (0, 60), (-85, -45), (1.7, 1.25, 12.6, 6.2), (0, 10, 20, 30, 40, 50, 60), (-85, -75, -65, -55, -45), "temperature, °C", "entropy of the reaction, J/(K mol)",
              yl=["−85", "−75", "−65", "−55", "−45"])
    f.curve(line, 0, 60, width=1.1, color="accent")
    for t, s in PAIRS:
        c.segment(f(t, s - ERROR), f(t, s + ERROR), width=1.0)
    measured(c, [f(t, s) for t, s in PAIRS])
    say(c, f(31, -52), "dots: two neighbours each", gap=0)
    say(c, f(3, -76), "line: from the whole curve", gap=0, color="accent")
