"""F1, Chapter 3, fig:bal-leak. The chain of f1-03-chain-total with a leak: B also turns into a substance D that nobody has measured."""

import math

from _f1_03 import BLUE, GREEN, RED

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl

LEAK = 0.4   # B to D, invented, in units of the rate constant of the two steps


def parts(t):
    """A to B with 1, B to C with 1, B to D with LEAK: [B] from the chain with the outflow 1 + LEAK."""
    a = math.exp(-t)
    b = (math.exp(-t) - math.exp(-(1 + LEAK) * t)) / LEAK
    gone = 1 - a - b
    return a, b, gone / (1 + LEAK)


# a second way: small steps
Y, DT = [1.0, 0.0, 0.0], 1e-4
for _ in range(20000):
    a, b, z = Y
    Y = [a - DT * a, b + DT * (a - (1 + LEAK) * b), z + DT * b]
assert all(abs(p - q) < 1e-4 for p, q in zip(parts(2.0), Y, strict=True))
END = 1 / (1 + LEAK)
assert f"{END:.2f}" == "0.71"


@figure("f1-03-leak", size=(FULL, 2.5), kind="graph",
        alt="A graph of the amount against time with three layers, A, B and C. At the start they fill the height of 1 mol. Then their top sinks, and it ends near "
            "0.71 mol. The gap up to 1 mol is marked with a question mark.")
def leak(c):
    f = pl.Frame(c, (0, 6), (0, 1.1), box=(0, 0, 11.5, 6.6))
    ts = [0.05 * i for i in range(121)]
    rows = [parts(t) for t in ts]
    lines = [[f(t, sum(r[:n])) for t, r in zip(ts, rows, strict=True)] for n in range(4)]
    for lo, hi, col in zip(lines, lines[1:], (BLUE, RED, GREEN), strict=False):
        c.polygon(lo + hi[::-1], fill=tint(col, 0.65), color="none", width=0)
    for p in lines[1:]:
        c.path(p, color="ink", width=1.0)
    c.segment(f(0, 1), f(6, 1), color="ink", width=1.2, dash="dashed")
    f.axes("time", "amount, mol", "", "", xticks=range(0, 7), yticks=(0, 0.5, 1), over=0.25)
    c.text(f(0.35, 0.3), "A", pos="center")
    c.text(f(1.7, 0.27), "B", pos="center")
    c.text(f(4.2, 0.4), "C", pos="center")
    c.text(f(4.2, 0.87), "?", pos="center", color=RED)
    c.text((12.0, f(0, 1)[1]), "what was there at the start", pos="right", gap=0)
    c.text((12.0, f(0, sum(rows[-1]))[1]), "what is found", pos="right", gap=0)
    c.view(-1.3, 19.4, -1.1, 7.4)
