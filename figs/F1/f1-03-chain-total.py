"""F1, Chapter 3, fig:bal-chain-total. A turns into B and B into C, both with the same rate constant. The three layers fill one height."""

import math

from _f1_03 import BLUE, GREEN, RED

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl


def parts(t):
    a = math.exp(-t)
    b = t * math.exp(-t)
    return a, b, 1 - a - b


assert [f"{x:.3f}" for x in parts(1)] == ["0.368", "0.368", "0.264"]


@figure("f1-03-chain-total", size=(FULL, 2.6), kind="graph",
        alt="A graph of the amount against time with three layers that always fill the height of 1 mol. The layer of A shrinks from all to almost nothing. "
            "The layer of B grows and shrinks again. The layer of C grows to almost all. At time 1 a line marks 0.368, 0.368 and 0.264.")
def chain_total(c):
    f = pl.Frame(c, (0, 6), (0, 1.1), box=(0, 0, 11.5, 7))
    ts = [0.05 * i for i in range(121)]
    zero = [f(t, 0) for t in ts]
    low = [f(t, parts(t)[0]) for t in ts]
    mid = [f(t, parts(t)[0] + parts(t)[1]) for t in ts]
    top = [f(t, 1) for t in ts]
    for lo, hi, col in ((zero, low, BLUE), (low, mid, RED), (mid, top, GREEN)):
        c.polygon(lo + hi[::-1], fill=tint(col, 0.65), color="none", width=0)
    for p in (low, mid, top):
        c.path(p, color="ink", width=1.0)
    f.axes("time", "amount, mol", "", "", xticks=range(0, 7), yticks=(0, 0.5, 1), over=0.25)
    c.segment(f(1, 0), f(1, 1), color="ink", width=1.2, dash="dashed")
    c.text(f(0.35, 0.3), "A", pos="center")
    c.text(f(2.0, 0.28), "B", pos="center")
    c.text(f(4.0, 0.6), "C", pos="center")
    for y, t in ((0.86, "C: 0.264 mol"), (0.55, "B: 0.368 mol"), (0.18, "A: 0.368 mol")):
        c.text((12.0, f(0, y)[1]), t, pos="right", gap=0)
    c.text((12.0, f(0, 1.08)[1]), "at time 1:", pos="right", gap=0)
    c.view(-1.3, 16.5, -1.1, 7.9)
