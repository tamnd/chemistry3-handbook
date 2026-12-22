"""P1, Chapter 12, fig:mag-lab-paper-waves. The first sheet of the lab on squared paper, half done."""

import numpy as np
from _p1_12 import DOWN, MARK, UP

from chb.figlib import FULL, figure, tint

A = [8 * 2 ** (-abs(x - 6) / 2) for x in range(0, 17, 2)]
B = [8 * 2 ** (-abs(x - 10) / 2) for x in range(0, 17, 2)]
assert A == [1, 2, 4, 8, 4, 2, 1, 0.5, 0.25] and B == [0.25, 0.5, 1, 2, 4, 8, 4, 2, 1]
K = 0.66                                        # cm for one square


@figure("p1-12-lab-paper-waves", size=(FULL, 2.95), kind="graph",
        alt="Squared paper, 16 squares wide. The wave of A has its top, 8 squares high, at 6, and the wave of B has the same "
            "top at 10. Both halve with every two squares. Crosses mark the first three sums, 1.25 at 0, 2.5 at 2 and 5 at 4.")
def paper_waves(c):
    c.fixed = 1.0
    for x in range(17):
        c.segment((K * x, 0), (K * x, 9 * K), color=tint(MARK, 0.7), width=0.4)
    for y in range(10):
        c.segment((0, K * y), (16 * K, K * y), color=tint(MARK, 0.7), width=0.4)
    c.segment((0, 0), (16 * K, 0), color="ink", width=1.1)
    for x in range(0, 17, 2):
        c.text((K * x, 0), str(x), pos="below", gap=4)
    xs = np.linspace(0, 16, 321)
    for at, col, name, row, s in ((6, DOWN, "A", A, "left"), (10, UP, "B", B, "right")):
        c.path([(K * x, K * 8 * 2 ** (-abs(x - at) / 2)) for x in xs], color=col, width=1.4)
        for x, h in zip(range(0, 17, 2), row, strict=True):
            c.circle((K * x, K * h), 0.06, fill=col, color=None)
        c.text((K * at, K * 8), f"wave of {name}", pos=s, gap=8, color=col)
    for x, h in list(zip(range(0, 17, 2), (a + b for a, b in zip(A, B, strict=True)), strict=True))[:3]:
        for t in (-1, 1):
            c.segment((K * x - 0.11, K * h - 0.11 * t), (K * x + 0.11, K * h + 0.11 * t), color="ink", width=1.3)
    c.text((K * 4, K * 5), "4 + 1 = 5", pos="left", gap=8)
