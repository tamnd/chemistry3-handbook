"""P1, Chapter 4, fig:nuc-charge-to-mass. Charge for each kilogram, on a log axis: the hydrogen ion, the seven values of
thomson1897 (1e-7 g for each unit of charge is 1e11 C/kg), and the electron today (CODATA 2022)."""

import math

from _p1_04 import NEG, POS, QM_E, QM_P, TH_ALL

from chb.figlib import WIDE, figure

LO, HI = 7, 12


@figure("p1-04-charge-to-mass", size=(WIDE, 1.75), kind="graph",
        alt="Three rows on a logarithmic axis of charge for each kilogram, from ten to the seven to ten to the twelve "
            "coulombs per kilogram. The hydrogen ion is a dot at 9.58 times ten to the seven. The seven values of Thomson "
            "from 1897 are dots between 6.7 and 9.1 times ten to the ten. The electron today is a dot at 1.76 times "
            "ten to the eleven, and an arrow says that this is 1836 times as much as for the hydrogen ion.")
def charge_to_mass(c):
    w = 1.45

    def x(v):
        return w * (math.log10(v) - LO)

    for k in range(LO, HI + 1):
        c.segment((w * (k - LO), 0), (w * (k - LO), 2.55), color="muted", width=0.25)
        c.label((w * (k - LO), 0), f"10^{{{k}}}", pos="below", gap=4, size="footnotesize")
    c.segment((0, 0), (w * (HI - LO), 0), color="ink", width=0.8)
    c.text((w * (HI - LO) / 2, -0.5), "charge for each kilogram, in C/kg", pos="below", gap=2)
    for y, v, col in ((2.05, QM_P, POS), (0.4, QM_E, NEG)):
        c.circle((x(v), y), 0.12, color=None, fill=col)
    c.points([(x(v), 1.225 + d) for v, d in zip(TH_ALL, (0.08, -0.08, 0.2, -0.2, 0, 0.1, -0.1), strict=True)],
             color=NEG, r=1.6)
    c.arrow((x(QM_P) + 0.2, 0.4), (x(QM_E) - 0.2, 0.4), color="ink", width=0.8)
    c.segment((x(QM_P), 1.85), (x(QM_P), 0.4), color=POS, width=0.7, dash="dashed")
    c.text((2.5 * w, 0.42), "1836 times", pos="above", gap=3)
    c.text((0, 2.05), "hydrogen ion", pos="left", gap=5, color=POS)
    c.text((0, 1.225), "the ray, 1897", pos="left", gap=5, color=NEG)
    c.text((0, 0.4), "electron, today", pos="left", gap=5, color=NEG)
