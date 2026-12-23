"""P3, Chapter 5, fig:low-slope. The Gibbs energy of the ammonia reaction from the yields of A. T. Larson and R. L. Dodge at 10 atm."""

import csv
import math

from _p3_05 import ENTROPY, GIBBS, R, dot, page, physics, top, words

from chb.figlib import FULL, figure


def points():
    out = []
    with open("data/P2/larson-dodge-1923/extract/table-2.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["p_atm"] == "10":
                T = float(r["T_C"]) + 273.15
                out.append((T, -2 * R * T * math.log(float(r["root_K_per_atm"]) / 1.01325) / 1000))
    return out


@figure("p3-05-slope-check", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Gibbs energy of the ammonia reaction against temperature. Eight points between 598 and 773 K lie on a straight line that climbs by 39.6 kJ/mol over 175 K. A triangle under the line gives the slope of 226 J/(mol K).")
def slope(c):
    page(c, FULL, 3.1)
    P = points()
    n = len(P)
    x, y = sum(p[0] for p in P) / n, sum(p[1] for p in P) / n
    s = sum((p[0] - x) * (p[1] - y) for p in P) / sum((p[0] - x) ** 2 for p in P)
    a, b = min(p[0] for p in P), max(p[0] for p in P)
    assert n == 8 and round(1000 * s, 1) == 226.1 and round(b - a) == 175 and round(s * (b - a), 1) == 39.6, (n, s, a, b)
    assert max(abs(p[1] - y - s * (p[0] - x)) for p in P) < 0.6
    f = physics.Frame(c, (580, 790), (15, 78), box=(1.2, 1.1, 12.9, 7.0))
    f.axes("", "", "", "", xticks=(600, 650, 700, 750), yticks=(20, 30, 40, 50, 60, 70))
    ya, yb = y + s * (a - x), y + s * (b - x)
    c.segment(tuple(f(a - 10, ya - 10 * s)), tuple(f(b + 10, yb + 10 * s)), color=GIBBS, width=1.6)
    for p in P:
        dot(c, f(*p), GIBBS, 0.1)
    c.segment(tuple(f(a, ya)), tuple(f(b, ya)), color=ENTROPY, width=1.2, dash="dashed")
    c.segment(tuple(f(b, ya)), tuple(f(b, yb)), color=ENTROPY, width=1.2, dash="dashed")
    words(c, *(f((a + b) / 2, ya) + (0, -0.3)), "175 K", ENTROPY)
    words(c, *(f(b, (ya + yb) / 2) + (-0.15, -0.6)), "39.6 kJ/mol", ENTROPY, pos="left")
    words(c, *f(640, 63), r"slope 226 J/(mol K) $= -\Delta S$", ENTROPY)
    top(c, 7.5, r"$\Delta G^\circ$ \strut in kJ/mol")
    words(c, 7.0, 0.35, "temperature in K")
