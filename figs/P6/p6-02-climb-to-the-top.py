"""P6, Chapter 2, fig:bol-climb. The ways of 300 molecules, and the factor of one exchange."""

from _p6_02 import FACTOR, FULL, GREY, MANY, MARK, SMALL, exp, ln_ways, page, pl, words

from chb.figlib import figure


@figure("p6-02-climb-to-the-top", size=(FULL, 2.9), kind="graph",
        alt="On the left the logarithm of the ways against the molecules on level 3, a round hill with its top at "
            "65. On the right the factor by which one more exchange changes the ways. It falls from more than "
            "three at 56 molecules to below one, and it passes one between 64 and 65.")
def f(c):
    page(c, FULL, 2.9)
    def crowd(up):
        return 2 * up, 300 - 3 * up, up

    ln = {u: ln_ways(*crowd(u)) for u in range(101)}
    assert max(ln, key=ln.get) == 65 and crowd(65) == (130, 105, 65) and abs(ln[65] - 312.518) < 0.001
    f = pl.Frame(c, (0, 100), (0, 330), box=(1.05, 1.4, 6.1, 5.9))
    f.axes("", "", xticks=(0, 25, 50, 65, 100), yticks=(0, 100, 200, 300), over=0.15)
    c.path([f(u, ln[u]) for u in ln], color=MANY, width=1.2)
    for u in range(0, 101, 5):
        c.circle(f(u, ln[u]), 0.06, color=MANY, width=0.5, fill=MANY, layer=MARK)
    c.segment(f(65, 0), f(65, ln[65]), color=GREY, width=0.8, dash="dashed")
    words(c, 0.4, 6.6, "logarithm of the ways", pos="right")
    step = {u: exp(ln[u + 1] - ln[u]) for u in range(56, 81)}
    assert step[64] > 1 > step[65] and 3.0 < step[56] < 3.5, step[56]
    g = pl.Frame(c, (55, 80), (0, 3.6), box=(8.0, 1.4, 12.8, 5.9))
    g.axes("", "", xticks=(55, 65, 75), yticks=(0, 1, 2, 3), over=0.15)
    c.segment(g(55, 1), g(80, 1), color=GREY, width=0.9, dash="dashed")
    for u, v in step.items():
        c.circle(g(u, v), 0.06, color=FACTOR, width=0.5, fill=FACTOR, layer=MARK)
    words(c, 7.4, 6.6, "factor of one more exchange", pos="right")
    words(c, *g(62.5, 2.75), "more ways", color=MANY, size=SMALL)
    words(c, *g(75.5, 0.7), "fewer ways", color=MANY, size=SMALL)
    words(c, 3.6, 0.45, "molecules on level 3")
    words(c, 10.4, 0.45, "molecules on level 3")
