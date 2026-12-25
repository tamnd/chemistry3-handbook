"""T1, Chapter 5, the lab. The salt in the bottle after each round: expected, and five invented readings."""

import random

from _t1 import GREY, MASS, ROUND, page, words
from _t1_05 import plot

from chb.figlib import FULL, figure

H = 2.8
FACTOR = 0.70                                                            # g on the scale for 1 g of salt, when the bottle is full
line = [40 * (1 - 0.8 ** n) for n in range(6)]
assert [round(s, 1) for s in line] == [0, 8.0, 14.4, 19.5, 23.6, 26.9]
rng, s, gain = random.Random(4), 0.0, []
for _ in range(5):
    s = (s + 10) * 0.8 * 0.985
    gain.append(round(FACTOR * s + rng.gauss(0, 0.35), 1))
assert gain == [5.5, 10.0, 13.1, 16.1, 18.4]
assert round(10 * 0.788 / (1 - 0.788)) == 37


@figure("t1-05-lab-salt-curve", size=(FULL, H), kind="graph",
        alt="Salt in the bottle against the round. The expected numbers are 8.0, 14.4, 19.5, 23.6 and 26.9 g, joined by a line, with a dashed limit at 40 g. Five invented readings lie a little below: about 7.9, 14.3, 18.7, 23.0 and 26.3 g.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.35, 1.1, 12.6, 5.75), (0, 6), (0, 45), range(7), (0, 10, 20, 30, 40), "round", "salt in the bottle, g", grid=True)
    c.path([at(0, 40), at(6, 40)], color=GREY, width=1.3, dash="dashed")
    words(c, at(0.15, 0)[0], at(0, 42.4)[1], "limit: 40 g", pos="right", gap=0, colour="mutedtext")
    c.path([at(n, v) for n, v in enumerate(line)], color=ROUND, width=1.6)
    for n, v in enumerate(line):
        c.circle(at(n, v), 0.07, color=ROUND, fill=ROUND)
        if n:
            words(c, at(n, 0)[0] - 0.12, at(0, v)[1] + 0.3, f"{v:.1f}", colour=ROUND)
    for n, g in enumerate(gain, 1):
        c.circle(at(n, g / FACTOR), 0.13, color=MASS, width=1.5)
    c.circle((9.0, 2.35), 0.07, color=ROUND, fill=ROUND)
    words(c, 9.25, 2.35, "expected", pos="right", gap=0, colour=ROUND)
    c.circle((9.0, 1.8), 0.13, color=MASS, width=1.5)
    words(c, 9.25, 1.8, "invented readings", pos="right", gap=0, colour=MASS)
