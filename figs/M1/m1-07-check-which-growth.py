"""M1, Chapter 7: check which growth."""

import math

from _m1_07 import ONE, THREE, TWO, graph, page, words

from chb.figlib import FULL, figure


H = 2.1


@figure("m1-07-check-which-growth", size=(0.85 * FULL, H), aspect="auto", kind="graph",
        alt="Mean length against conversion in percent for the samples 1, 2 and 3. Sample 1 stays low and shoots up at the end. Sample 2 is high at once and "
            "falls a little. Sample 3 is a straight line through zero.")
def growth(c):
    page(c, 0.85 * FULL, H)
    f = graph(c, (0, 100), (0, 105), (1.45, 1.15, 10.0, 4.6), (0, 20, 40, 60, 80, 100), (0, 50, 100), "conversion in percent", "mean length in units")
    f.curve(lambda x: 1 / (1 - x / 100), 0, 99, color=ONE, width=1.8, n=300)
    f.curve(lambda x: 80 * (x / 100) / -math.log(1 - x / 100), 0.05, 97, color=TWO, width=1.8, dash="dashed", n=160)
    f.curve(lambda x: x, 0, 97, color=THREE, width=1.8, dash="dotted", n=20)
    for t, p, ink in (("1", (84, 17), ONE), ("2", (12, 86), TWO), ("3", (33, 44), THREE)):
        words(c, *f(*p), t, ink)
