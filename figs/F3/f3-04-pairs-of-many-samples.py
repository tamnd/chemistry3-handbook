"""F3, Chapter 4, fig:tru-pairs-of-many-samples. Pairs of results for samples that differ, and the differences of the same pairs."""

import math
import random

from _f3_04 import LATER, READ, SPREAD

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

SIGMA, N = 0.15, 12                                    # g/L, made up
_g = random.Random(8)
TRUTH = [_g.uniform(4.6, 9.4) for _ in range(N)]
PAIRS = [tuple(round(t + _g.gauss(0, SIGMA), 2) for _ in range(2)) for t in TRUTH]
D = [a - b for a, b in PAIRS]
S = math.sqrt(sum(d * d for d in D) / (2 * N))
assert max(abs(d) for d in D) < 0.5 and 0.10 < S < 0.20 and any(d > 0 for d in D) and any(d < 0 for d in D)


@figure("f3-04-pairs-of-many-samples", size=(WIDE, 3.3), aspect="auto", kind="graph",
        alt="Two graphs over the same twelve samples. In the upper one each sample has two dots close together, and the pairs lie anywhere between "
            "4.5 and 9.5 grams per litre. In the lower one each sample has one stroke from zero to the difference of its two results, some up "
            "and some down, all shorter than 0.5 grams per litre.")
def pairs_of_many_samples(c):
    c.view(0, 306, 0, 237.6)
    top = ph.Frame(c, (0.4, N + 0.6), (4, 10), box=(34, 128, 300, 222))
    top.axes("", "", xticks=[], yticks=(4, 6, 8, 10), over=(0, 0))
    for i, (a, b) in enumerate(PAIRS, 1):
        c.point(top(i - 0.14, a), color=READ, r=2.3)
        c.point(top(i + 0.14, b), color=LATER, r=2.1, hollow=True)
    # 1 g/L is 15.7 points above, and five times as much below.
    k = 5 * (222 - 128) / 6
    low = ph.Frame(c, (0.4, N + 0.6), (-0.5, 0.5), box=(34, 24, 300, 24 + k))
    low.axes("", "", xticks=range(1, N + 1), yticks=(-0.4, 0, 0.4), yticklabels=("-0.4", "0", "0.4"), over=(0, 0))
    c.segment(low(0.4, 0), low(N + 0.6, 0), width=0.7)
    for i, d in enumerate(D, 1):
        c.segment(low(i, 0), low(i, d), color=SPREAD, width=1.2)
        c.point(low(i, d), color=SPREAD, r=2.1)
    c.text((34, 231), "(a) both results, g/L", pos="right", gap=0)
    c.text((34, 24 + k + 9), "(b) first minus second, g/L", pos="right", gap=0)
    c.text((167, 4), "sample", gap=0)
