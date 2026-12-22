"""F1, Chapter 3, fig:bal-family. All equations for two permanganates: peroxide to the right, oxygen gas upwards."""

from fractions import Fraction as F

from _f1_03 import BOTTLE, FAMILY, GREEN, KMSHO, RED, check

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

for h in range(0, 9):
    check(BOTTLE, (-2, -h, -3, 1, 2, F(5 + h, 2), h + 3), KMSHO)


@figure("f1-03-family", size=(FULL, 2.6), kind="graph",
        alt="A graph of the oxygen molecules made against the peroxide molecules used, for two permanganates. A straight line climbs from 2.5 at zero by "
            "one half for each peroxide. Filled points lie at 1 and 3, 3 and 4, 5 and 5, 7 and 6. Open points between them have half molecules.")
def family(c):
    f = pl.Frame(c, (0, 8.4), (0, 7), box=(0, 0, 11, 7))
    f.axes(r"\mathrm{H_2O_2}", r"\mathrm{O_2}", "", "", xticks=range(0, 9), yticks=range(0, 8), over=0.25)
    c.segment(f(0, 2.5), f(8.4, 6.7), color=GREEN, width=1.7)
    for h in (0, 2, 4, 6, 8):
        c.circle(f(h, 2.5 + h / 2), 0.13, fill="white", color="ink", width=1.0)
    names = ("first", "second", "third", "fourth")
    for (k, nu), name in zip(FAMILY.items(), names, strict=True):
        assert nu[5] == F(5 + k, 2)
        c.circle(f(k, nu[5]), 0.18, fill="ink", color="ink")
        c.text(f(k, nu[5]), name, pos="above left", gap=5)
    a, b, d = f(5, 5), f(7, 5), f(7, 6)
    c.segment(a, b, color=RED, width=1.2)
    c.arrow(b, (d[0], d[1] - 0.2), color=RED, width=1.2)
    c.text(((a[0] + b[0]) / 2, a[1]), "2 more", pos="below", gap=4, color=RED)
    c.text((b[0], (b[1] + d[1]) / 2), "1 more", pos="right", gap=5, color=RED)
    c.view(-1.0, 13.6, -1.0, 7.9)
