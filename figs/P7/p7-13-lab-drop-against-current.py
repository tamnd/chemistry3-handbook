"""P7, Chapter 13, fig:pwr-lab-drop-against-current. The forecast of the home lab, with invented readings."""

from _p7 import invented
from _p7_13 import graph, page, say

from chb.figlib import FULL, figure

OHM = (500, 100, 20)
NEW = ((1.598, 1.597), (1.598, 1.593), (1.597, 1.574))
OLD = ((1.312, 1.307), (1.312, 1.288), (1.311, 1.200))


def drops(pairs):
    """(current in mA, drop in mV) for the three loads."""
    return [(1000 * u / r, 1000 * (rest - u)) for r, (rest, u) in zip(OHM, pairs, strict=True)]


@figure("p7-13-lab-drop-against-current", size=(FULL, 2.9), kind="graph",
        alt="Drop of the voltage from 0 to 120 millivolts against current from 0 to 90 milliamperes. Open rings of a new battery at 3, 16 and 79 milliamperes lie on a flat line that ends at 23 millivolts. Open rings of an old battery at 3, 13 and 60 lie on a steep line that ends at 111.")
def drop(c):
    page(c, FULL, 2.9)
    f = graph(c, (0, 90), (0, 120), (1.4, 1.25, 10.6, 6.5), (0, 20, 40, 60, 80), (0, 20, 40, 60, 80, 100, 120), "current, mA", "drop of the voltage, mV")
    for pairs, colour, words in ((NEW, "accent", "new: 0.3 ohm"), (OLD, "#C2410C", "old: 1.9 ohm")):
        pts = drops(pairs)
        slope = pts[-1][1] / pts[-1][0]
        assert abs(slope - (0.3 if pairs is NEW else 1.9)) < 0.06
        end = min(88, 118 / slope)
        c.segment(f(0, 0), f(end, slope * end), color=colour, width=1.2)
        invented(c, [f(*p) for p in pts], colour=colour, r=0.1)
        say(c, f(*pts[-1]), words, pos="right" if pairs is OLD else "above", gap=6, color=colour)
    say(c, (10.8, 3.6), "invented", gap=0)
    say(c, (10.8, 3.1), "readings", gap=0)
