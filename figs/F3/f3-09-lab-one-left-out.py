"""F3, Chapter 9, fig:fit-lab-one-left-out. Each gas standard read back from the line of the four others, minus its label."""

import math

from _f3_09 import CYL, FRACTION, ORDER, RATIO, READ, fit, frame, near

from chb.figlib import WIDE, figure

T95 = 4.30                                       # Student, two degrees of freedom
MISS, U = [], []
for k in ORDER:
    rest = [j for j in ORDER if j != k]
    L = fit([FRACTION[j] for j in rest], [repr(RATIO[j]) for j in rest])
    x0 = (RATIO[k] - L.a) / L.b
    MISS.append(x0 - FRACTION[k])
    U.append(L.u / L.b * math.sqrt(1 + 1 / 4 + (x0 - L.xm) ** 2 / L.sxx))
    if k == "S097":
        assert near((CYL - L.a) / L.b, 49.536, 3)
assert [round(v, 3) for v in MISS] == [-0.059, 0.072, -0.031, -0.011, 0.017] and [round(v, 3) for v in U] == [0.055, 0.012, 0.043, 0.051, 0.068]


@figure("f3-09-lab-one-left-out", size=(WIDE, 2.4), kind="graph",
        alt="Five points with bars, for the five standards. The values read back minus the labels are -0.059, 0.072, -0.031, -0.011 and "
            "0.017 micromoles per mole. The long bars of four of them reach zero. The bar of S097 is short, from 0.021 to 0.123, "
            "and does not reach zero.")
def one_left_out(c):
    f = frame(c, (0, 5), (-0.33, 0.33), (0, 0, 9.0, 4.4), x="", y=r"\Delta x", yunit="µmol/mol", xticks=(), yticks=(-0.3, -0.2, -0.1, 0, 0.1, 0.2, 0.3),
              xat=-0.33)
    c.segment(f(0, 0), f(5, 0), width=0.8)
    for i, (k, d, u) in enumerate(zip(ORDER, MISS, U, strict=True)):
        c.segment(f(i + 0.5, d - T95 * u), f(i + 0.5, d + T95 * u), color=READ, width=0.8)
        c.segment(f(i + 0.5, d - u), f(i + 0.5, d + u), color=READ, width=3.0)
        f.point(i + 0.5, d, color=READ, r=2.6)
        c.text(f(i + 0.5, -0.33), k, pos="below", size="footnotesize", gap=3)
