"""M1, Chapter 10: problem second hump."""

import math

from _m1_10 import ONE, graph, page, peak

from chb.figlib import FULL, figure


H = 2.1


@figure("m1-10-problem-second-hump", size=(FULL, H), aspect="auto", kind="graph",
        alt="Mass against the logarithm of the chain mass from 2000 to 60,000 g/mol. A high peak at 10,000 and a small one at 20,000, a tenth as high.")
def hump(c):
    page(c, FULL, H)
    marks = (2000, 5000, 10000, 20000, 50000)
    f = graph(c, (3.3, 4.8), (0, 1.1), (0.9, 1.2, 12.9, 4.6), tuple(math.log10(m) for m in marks), (), "mass of the chains in g/mol", "mass", xl=tuple(f"{m:,}".replace(",", "{,}") if m > 9999 else str(m) for m in marks))
    f.curve(lambda x: peak(x, 10000, 1) + peak(x, 20000, 0.1), 3.3, 4.8, color=ONE, width=1.9, n=300)
