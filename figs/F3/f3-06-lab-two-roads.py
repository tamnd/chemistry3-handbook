"""F3, Chapter 6, fig:prp-lab-two-roads. The two results of the simulated run."""

import statistics
from math import hypot, sqrt

from _f3_06 import LATER, MEAN, READ
from _f3_06_lab import FOLDED, MEAN_T, P_FOUR, THICK, U

from chb.figlib import FULL, figure

S = statistics.stdev(THICK)
U_MASS = MEAN_T / 100 * sqrt((100 * S / MEAN_T) ** 2 / 4 + U["scale"] ** 2 + U["density"] ** 2 + U["ruler"] ** 2)
U_FOLD = FOLDED * P_FOUR / 100
assert [f"{t:.2f}" for t in THICK] == ["15.23", "14.91", "14.89", "15.18"]
assert f"{MEAN_T:.2f} {S:.2f} {100 * S / MEAN_T:.1f} {U_MASS:.2f}" == "15.05 0.18 1.2 0.20"
assert f"{FOLDED:.1f} {U_FOLD:.1f} {FOLDED - MEAN_T:.1f}" == "17.6 1.1 2.5" and FOLDED - MEAN_T > 2 * hypot(U_MASS, U_FOLD)
assert f"{MEAN_T * hypot(U['cuts'], U['steps']) / 100:.2f}" == "0.04" and 5 < U_FOLD / U_MASS < 6


@figure("f3-06-lab-two-roads", size=(FULL * 0.9, 1.7), kind="graph",
        alt="An axis from 14 to 19 micrometres. The road by mass has a point at 15.05 with a short bar of 0.20 on each side. The road by folding has a point at "
            "17.6 with a bar of 1.1 on each side. The bars do not touch.")
def lab_two_roads(c):
    def x(t):
        return 2.3 * (t - 14)
    c.arrow((x(13.7), 0), (x(19.3), 0), width=0.9)
    for t in range(14, 20):
        if t < 20:
            c.segment((x(t), 0), (x(t), 0.12), width=0.8)
            c.text((x(t), -0.35), str(t))
    c.text((x(16.5), -0.95), "thickness, in µm")
    for y, m, u, name, colour in ((0.85, MEAN_T, U_MASS, "by mass", READ), (1.75, FOLDED, U_FOLD, "by folding", MEAN)):
        c.segment((x(m - u), y), (x(m + u), y), color=colour, width=2.4)
        for e in (m - u, m + u):
            c.segment((x(e), y - 0.13), (x(e), y + 0.13), color=colour, width=1.2)
        c.point((x(m), y), r=3.0, color=colour)
        c.text((x(13.6), y), name, pos="left", gap=0, color=colour)
    c.segment((x(15.0), 0), (x(15.0), 2.2), color=LATER, width=0.9, dash="dashed")
