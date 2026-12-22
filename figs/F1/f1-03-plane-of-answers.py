"""F1, Chapter 3, fig:bal-plane. Every balanced equation of the violet flask is a point; the measured ratio picks one line.

The web page has a moving version, `interactive/plane-of-answers`, where the reader sets both free numbers.
"""

from fractions import Fraction as F

from _f1_03 import BOTTLE, FAMILY, GREEN, KMSHO, RED, check

from chb.figlib import FULL, figure
from chb.figlib import physics as pl


def column(s, h):
    return check(BOTTLE, (-2 * s, -h, -3 * s, s, 2 * s, F(5 * s + h, 2), h + 3 * s), KMSHO)


@figure("f1-03-plane-of-answers", size=(FULL, 3.0), kind="graph",
        alt="A graph with the permanganate that goes in from 0 to 6 across and the peroxide from 0 to 16 upwards. Points stand at 0, 2, 4 and 6 permanganate "
            "for each whole number of peroxide, filled where all numbers are whole. A line through zero, 2 and 5, 4 and 10, 6 and 15 holds the equations "
            "with one oxygen gas for each peroxide. The four equations of the opening stand above 2, at 1, 3, 5 and 7.")
def plane(c):
    f = pl.Frame(c, (0, 6.7), (0, 16.6), box=(0, 0, 12, 7.6))
    f.axes(r"\mathrm{KMnO_4}", r"\mathrm{H_2O_2}", "", "", xticks=(0, 2, 4, 6), yticks=(0, 5, 10, 15), over=0.25)
    c.segment(f(0, 0), f(6.48, 16.2), color=GREEN, width=1.8)
    for s in range(4):
        for h in range(17):
            if s + h == 0:
                continue
            gas = column(s, h)[5]
            assert (gas == h) == (h == 5 * s)
            whole = gas.denominator == 1
            c.circle(f(2 * s, h), 0.11 if whole else 0.09, fill="ink" if whole else "white", color="ink", width=0.8)
    for (k, nu), name in zip(FAMILY.items(), ("first", "second", "third", "fourth"), strict=True):
        assert tuple(column(1, k)) == tuple(nu)
        c.circle(f(2, k), 0.21, fill="none", color=RED, width=1.3)
        c.text(f(2, k), name, pos="left" if k == 7 else "right", gap=7, color=RED)
    c.text((12.5, f(0, 16.2)[1]), "one $\\mathrm{O_2}$ for each $\\mathrm{H_2O_2}$:", pos="right", gap=0, color=GREEN)
    c.text((12.5, f(0, 16.2)[1] - 0.65), "the burette reads 20.0 mL", pos="right", gap=0, color=GREEN)
    c.text((12.5, 9.1), "above the line: peroxide", pos="right", gap=0)
    c.text((12.5, 8.5), "also falls apart on its own", pos="right", gap=0)
    c.text((12.5, 3.7), "below the line: more gas", pos="right", gap=0)
    c.text((12.5, 3.1), "than peroxide", pos="right", gap=0)
    c.view(-1.2, 19.4, -1.0, 9.5)
