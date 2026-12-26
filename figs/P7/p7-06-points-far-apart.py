"""P7, Chapter 6, fig:ent-points-far-apart. Two errors of an entropy from two readings."""

import math

from _p7 import page
from _p7_06 import CURVE, entropy, graph, say

from chb.figlib import FULL, MARK, figure

EPS, BEND = 0.05, abs(CURVE[2])


def reading(d):
    return entropy(math.sqrt(2) * EPS / d)


def bend(d):
    return entropy(BEND * d)


BEST = math.sqrt(math.sqrt(2) * EPS / BEND)
assert round(BEST, 1) == 5.0 and round(reading(10), 1) == 0.7 and round(reading(BEST) + bend(BEST), 1) == 2.7


@figure("p7-06-points-far-apart", size=(FULL, 2.7), kind="graph",
        alt="The error of an entropy against the distance of the two temperatures, from 0 to 40 kelvins. The error of reading falls from 7 at one kelvin to 0.2. The error by the bend rises along a "
            "straight line to 11 at 40 kelvins, if both readings lie to one side. The two cross at 5 kelvins.")
def distance(c):
    page(c, FULL, 2.7)
    f = graph(c, (0, 40), (0, 8), (1.5, 1.25, 12.6, 5.95), (0, 5, 10, 20, 30, 40), (0, 2, 4, 6, 8), "distance of the two temperatures, K", "error of the entropy, J/(K mol)")
    f.curve(reading, 0.86, 40, width=1.7, color="ink")
    f.curve(bend, 0, 29, width=1.7, dash="dashed", color="accent")
    c.circle(f(BEST, reading(BEST)), 0.09, fill="ink", layer=MARK)
    say(c, f(2, 6.6), "errors of reading", gap=0)
    say(c, f(20, 7.2), "the bend, if both", pos="left", gap=0, color="accent")
    say(c, f(20, 6.45), "lie to one side", pos="left", gap=0, color="accent")
    say(c, f(29, 0.95), "the bend does no harm", pos="center", gap=0, color="mutedtext")
    say(c, f(29, 1.75), "25 °C in the middle:", pos="center", gap=0, color="mutedtext")
