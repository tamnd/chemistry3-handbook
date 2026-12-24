"""P6, Chapter 1, fig:thr-check-how-wide. The question: three widths without their numbers of squares."""

from _p6_01 import FACTOR, FULL, GREY, MANY, WAY, exp, page, pl, sqrt, words

from chb.figlib import figure


@figure("p6-01-check-how-wide", size=(FULL, 2.35), kind="graph",
        alt="Three curves of equal height over the share of marks from 30 to 70 percent. A is the widest, C is the "
            "narrowest, and B lies between them.")
def f(c):
    page(c, FULL, 2.35)
    f = pl.Frame(c, (30, 70), (0, 1.15), box=(1.0, 1.2, 12.2, 5.3))
    f.axes("", "", xticks=(30, 40, 50, 60, 70), yticks=(), over=0.2)
    words(c, 6.6, 0.3, "share of marks / \\%")
    words(c, 1.0, 5.65, "chance, each curve drawn to the same height", pos="right", color=GREY)
    for name, n, at, col, dash in (("A", 100, 44.6, FACTOR, "solid"), ("B", 400, 47.1, MANY, "dashed"), ("C", 1600, 50, WAY, "solid")):
        s = 50 / sqrt(n)
        f.curve(lambda x, s=s: exp(-((x - 50) ** 2) / (2 * s * s)), 30, 70, color=col, dash=dash, n=400)
        y = exp(-((at - 50) ** 2) / (2 * s * s))
        if name == "C":                 # inside its own curve, for B is near on both sides
            words(c, *f(50.6, 0.3), name, color=col)
        else:
            words(c, *(f(at, y) + (-0.12, 0.08)), name, pos="left", color=col)
