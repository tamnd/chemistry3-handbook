"""P2, Chapter 4, fig:why-entropy-adds. ln W of two solids that share 50 packets, and their sum."""

import math

from _p2_04 import SURR, ways

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

A = [math.log(ways(25, k)) for k in range(51)]
B = A[::-1]
S = [a + b for a, b in zip(A, B, strict=True)]
assert max(range(51), key=S.__getitem__) == 25
_a, _b = ways(25, 39) / ways(25, 40), ways(25, 11) / ways(25, 10)
assert (f"{_a:.3f}", f"{_b:.2f}", f"{_a * _b:.2f}") == ("0.625", "3.18", "1.99")


@figure("p2-04-entropy-adds", size=(WIDE, 3.1), aspect="auto", kind="graph",
        alt="Three curves against the packets in solid A, from 0 to 50. The entropy of A rises, steeply at first and then less "
            "and less. The entropy of B falls, slowly at first and then steeply. Their sum is a hill with its top at 25. "
            "Short lines show the slopes at 40, flat for A and steep for B, and at 25, where they are the same.")
def entropy_adds(c):
    pl.plot_frame(c, 0, 50, 0, 72, x="", y="$S/k_\\mathrm{B} = \\ln W$", xticks=(0, 10, 25, 40, 50), yticks=(0, 20, 40, 60))
    for y, colour, w in ((A, SURR, 1.4), (B, "accent", 1.4), (S, "ink", 1.4)):
        c.path(list(enumerate(y)), color=colour, width=w)
    c.helper((25, 0), (25, S[25]))
    for k in (25, 40):
        for y, colour in ((A, SURR), (B, "accent")):
            m, d = (y[k + 1] - y[k - 1]) / 2, 8
            c.path([(k - d, y[k] - m * d), (k + d, y[k] + m * d)], color="ink", width=0.8)
            c.point((k, y[k]), color=colour, r=1.7)
    c.text((8.5, A[8] - 3), "A", pos="below right", color=SURR)
    c.text((8.5, B[8] + 2), "B", pos="above", color="accent")
    c.text((25, S[25] + 1), "A and B together", pos="above")
    c.text((32.5, -9), "packets in A", pos="center")
