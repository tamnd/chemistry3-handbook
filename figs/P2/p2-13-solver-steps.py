"""P2, Chapter 13, fig:sea-solver-steps. Halving an interval until only one pH is left that has the measured alkalinity."""

from _p2_13 import ACID, LAST, MARK, charge, constants, find_ph

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

A, C, K = LAST[3], LAST[2] * 1e-6, constants(*LAST[:2])
P = find_ph(A * 1e-6, C, K)
STEPS, LO, HI = [], 7.0, 9.0
for _ in range(12):
    m = (LO + HI) / 2
    v = charge(10 ** -m, C, K) * 1e6
    STEPS.append((LO, HI, m, v))
    LO, HI = (m, HI) if v < A else (LO, m)
assert [round(s[3]) for s in STEPS[:6]] == [2281, 2726, 2467, 2366, 2321, 2300] and LO < P < HI and round(P, 3) == 8.038


@figure("p2-13-solver-steps", size=(FULL, 2.8), kind="graph", aspect="auto",
        alt="Left: the alkalinity that the water would have, against the pH from 7.5 to 8.6, a rising curve, and a level line at the "
            "measured 2305. Numbered dots on the curve: 1 at pH 8, 2 at 8.5, 3 at 8.25, 4 at 8.125. Right: the bars "
            "that are left after each step, from 7 to 9 at the top, each half as long as the one before; they close on 8.038.")
def solver_steps(c):
    f = pl.Frame(c, (7.5, 8.6), (2050, 2800), box=(0.9, 0.6, 6.2, 4.6))
    f.axes("\\mathrm{pH}", "\\text{charge}", yunit="µmol/kg", xticks=(7.5, 8, 8.5), yticks=(2200, 2400, 2600, 2800))
    f.curve(lambda p: charge(10 ** -p, C, K) * 1e6, 7.5, 8.55, color=MARK, width=1.7)
    c.segment(f(7.5, A), f(8.6, A), color=ACID, width=0.9, dash="dashed")
    c.text(f(7.52, A + 45), "measured: 2305", pos="right", gap=0, color=ACID, halo=True)
    c.points([f(s[2], s[3]) for s in STEPS[:4]], color="ink", r=2.6)
    for i, s in enumerate(STEPS[:4]):
        c.text(f(s[2] + 0.02, s[3] - 30), str(i + 1), pos="right", gap=0.02, halo=True)
    g = pl.Frame(c, (7, 9), (0, 8), box=(8.0, 0.6, 12.6, 4.6))
    g.axes("\\mathrm{pH}", "", xticks=(7, 8, 9), yticks=())
    for i, s in enumerate(STEPS[:7]):
        c.segment(g(s[0], 7.3 - i), g(s[1], 7.3 - i), color=MARK, width=3.0)
        c.text((7.85, g(7, 7.3 - i)[1]), str(i + 1), pos="left", gap=0)
    c.segment(g(P, 0), g(P, 8), color=ACID, width=0.9, dash="dashed")
    c.text(g(P + 0.06, 0.45), "8.038", pos="right", gap=0, color=ACID, halo=True)
