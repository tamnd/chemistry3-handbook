"""T1, Chapter 2, the lab. Invented readings: ten jugs of 5 s and ten of 10 s, made by a computer with a fixed start."""

import math

from _t1 import GREY, MASS, WATER, page, tint, words

from chb.figlib import FULL, figure

H = 2.2
SHORT = [v / 5 * 0.06 for v in (300, 275, 310, 315, 315, 300, 305, 290, 305, 285)]          # mL in 5 s, as L/min
LONG = [v / 10 * 0.06 for v in (575, 595, 605, 600, 605, 620, 600, 590, 590, 605)]
A, B, X0, X1 = 3.2, 4.0, 3.4, 12.9


def stats(x):
    m = sum(x) / len(x)
    return m, math.sqrt(sum((v - m) ** 2 for v in x) / (len(x) - 1))


assert ["{:.2f} {:.2f}".format(*stats(x)) for x in (SHORT, LONG)] == ["3.60 0.16", "3.59 0.07"]


def at(q):
    return X0 + (X1 - X0) * (q - A) / (B - A)


@figure("t1-02-lab-spread-of-flows", size=(FULL, H), kind="graph",
        alt="A ruler of the flow from 3.2 to 4.0 litres per minute with two rows of ten points. The upper row, runs of 5 seconds, reaches from 3.30 to 3.78. The lower row, runs of 10 seconds, reaches from 3.45 to 3.72. A triangle under each row marks its mean, 3.60 and 3.59. The words say: invented readings.")
def way(c):
    page(c, FULL, H)
    base = 1.25
    c.path([(X0 - 0.15, base), (X1 + 0.25, base)], arrow="->", width=1.1)
    for k in range(9):
        q = A + 0.1 * k
        c.segment((at(q), base - 0.1), (at(q), base + 0.1), width=0.8)
        words(c, at(q), base - 0.4, f"{q:.1f}")
    words(c, (X0 + X1) / 2, 0.35, "flow in L/min", colour="mutedtext")
    for y, xs, colour, name in ((4.1, SHORT, MASS, ["ten runs", "of 5 s"]), (2.35, LONG, WATER, ["ten runs", "of 10 s"])):
        words(c, 1.55, y + 0.15, name)
        c.segment((X0, y), (X1, y), color="light", width=0.8)
        seen = {}
        for q in sorted(xs):
            n = seen[round(q, 3)] = seen.get(round(q, 3), 0) + 1
            c.circle((at(q), y + 0.13 + 0.27 * (n - 1)), 0.12, color=colour, width=0.8, fill=tint(colour, 0.4))
        m = at(stats(xs)[0])
        c.path([(m, y - 0.05), (m - 0.17, y - 0.38), (m + 0.17, y - 0.38)], closed=True, width=0.8, fill="ink")
    words(c, 1.55, 5.25, "invented readings", colour=GREY)
