"""F3, Chapter 6, fig:prp-data-crowd. Ten thousand simulated weights of carbon dioxide, one draw for both oxygens."""

import statistics
from random import Random

from _f3_06 import MEAN, SPREAD
from _f3_06_lab import CO2

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

G = Random(1)
ONE, TWO = [], []
for _ in range(10000):
    _c, _o, _q = G.uniform(12.0096, 12.0116), G.uniform(15.99903, 15.99977), G.uniform(15.99903, 15.99977)
    ONE.append(_c + 2 * _o)
    TWO.append(_c + _o + _q)
M, S = statistics.mean(ONE), statistics.stdev(ONE)
assert f"{M:.4f} {S:.5f} {statistics.stdev(TWO):.5f}" == "44.0094 0.00072 0.00065" and abs(S - CO2[1]) < 1e-5
LO, HI, N = 44.0076, 44.0112, 30
WIDE = (HI - LO) / N
COUNTS = [0] * N
for _v in ONE:
    COUNTS[int((_v - LO) / WIDE)] += 1


@figure("f3-06-data-crowd", size=(FULL * 0.9, 2.3), aspect="auto", kind="graph",
        alt="A histogram from 44.0076 to 44.0112. It rises on a straight line, has a flat top in the middle, and falls on a straight line. Dashed lines stand at "
            "the mean 44.0094 and 0.0007 to each side of it.")
def data_crowd(c):
    top = max(COUNTS)
    f = ph.Frame(c, (44.0074, 44.0114), (0, 1.2 * top))
    ticks = (44.008, 44.009, 44.010, 44.011)
    f.axes("", "", xticks=ticks, xticklabels=[f"{t:.3f}" for t in ticks], yticks=(), over=(0, 0))
    for k, q in enumerate(COUNTS):
        a, b = LO + k * WIDE, LO + (k + 1) * WIDE
        c.polygon([f(a, 0), f(b, 0), f(b, q), f(a, q)], color=SPREAD, width=0.5, fill=tint(SPREAD, 0.65))
    for v in (M - S, M, M + S):
        c.segment(f(v, 0), f(v, 1.15 * top), color=MEAN, width=1.0, dash="dashed")
    c.text(f(44.0094, -0.27 * top), "weight of the molecule")
