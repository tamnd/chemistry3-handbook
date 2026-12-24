"""B1, Chapter 6, fig:hbn-lab-coins. One simulated run of the lab with four coins, with the two equations and one standard deviation."""

import math
import random

from _b1 import page
from _b1_06 import curve, words
from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.5
random.seed(8)


def slip():
    return random.randint(1, 6)


ONE = [sum(slip() <= k for _ in range(40)) / 40 for k in (2, 3, 4)]
TWO = [sum(slip() == 1 and slip() <= 2 for _ in range(20)) / 20, sum(slip() <= 3 for _ in range(20)) / 20,
       sum(not (slip() == 6 and slip() >= 5) for _ in range(20)) / 20]
RULES = ((1, ONE, (1 / 3, 1 / 2, 2 / 3), 40, "each by itself", "#6B7280"), (4, TWO, (1 / 18, 1 / 2, 17 / 18), 20, "all four together", "#BE123C"))


@figure("b1-06-lab-dice-seats", size=(FULL, H), kind="graph",
        alt="Two graphs of the share of heads against the pressure, at half, one and two times the half pressure. Left, each coin by itself: three points near a curve through 0.33, 0.50 and 0.67. Right, all four together: three points near a steep S curve through 0.06, 0.50 and 0.94. Each point has a short bar.")
def f(c):
    page(c, FULL, H)
    for k, (n, seen, true, draws, name, colour) in enumerate(RULES):
        f = ph.Frame(c, (0, 2.4), (0, 1), box=(1.2 + 6.7 * k, 1.05, 6.3 + 6.7 * k, 5.2))
        f.axes("", "Y", "", "", xticks=(0, 0.5, 1, 2), yticks=(0, 0.25, 0.5, 0.75, 1), yticklabels=("0", "", "0.5", "", "1"), xticklabels=("0", r"\text{half}", r"\text{equal}", r"\text{double}"))
        curve(c, f, 1.0, n, colour, width=1.3)
        for x, y, t in zip((0.5, 1, 2), seen, true, strict=True):
            s = math.sqrt(t * (1 - t) / draws)
            a, b = f(x, max(0, y - s)), f(x, min(1, y + s))
            c.segment(a, b, color="ink", width=1.0)
            for q in (a, b):
                c.segment((q[0] - 0.09, q[1]), (q[0] + 0.09, q[1]), color="ink", width=1.0)
            c.circle(f(x, y), 0.09, fill=colour, color="ink", width=0.7)
        words(c, f(1.25, 1.1), name, "center", colour)
