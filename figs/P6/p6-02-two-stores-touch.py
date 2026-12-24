"""P6, Chapter 2, fig:bol-two-stores-touch. Two solids with different packets share 200 units: exact counts."""

from _p6_02 import ENERGY, FULL, GREY, MANY, WAY, log, page, pl, sharings, sqrt, words

from chb.figlib import figure


@figure("p6-02-two-stores-touch", size=(FULL, 2.7), kind="graph",
        alt="On the left the logarithm of the ways of both solids against the energy of B, a round hill with its "
            "top at 82 units. On the right two curves for the share of its ways that each solid keeps for two "
            "units. The curve of A falls, that of B rises, and they cross near 82 units.")
def f(c):
    page(c, FULL, 2.7)
    ln = {e: log(sharings(100, 200 - e)) + log(sharings(100, e // 2)) for e in range(0, 201, 2)}
    top = max(ln, key=ln.get)
    assert top == 82
    f = pl.Frame(c, (20, 160), (200, 240), box=(1.15, 1.35, 6.1, 5.4))
    f.axes("", "", xticks=(40, 82, 120, 160), yticks=(200, 210, 220, 230, 240), over=0.15)
    c.path([f(e, ln[e]) for e in range(20, 161, 2)], color=MANY, width=1.5)
    c.segment(f(82, 200), f(82, ln[82]), color=GREY, width=0.8, dash="dashed")
    words(c, 0.4, 6.1, "logarithm of all ways", pos="right")
    a = [(e, sharings(100, 200 - e - 2) / sharings(100, 200 - e)) for e in range(20, 161, 2)]
    b = [(e, sharings(100, e // 2 - 1) / sharings(100, e // 2)) for e in range(20, 161, 2)]
    assert abs(sqrt(dict(a)[82]) - 0.544) < 0.002 and abs(dict(b)[82] - 0.29) < 0.005, (dict(a)[82], dict(b)[82])
    g = pl.Frame(c, (20, 160), (0, 0.5), box=(8.0, 1.35, 12.7, 5.4))
    g.axes("", "", xticks=(40, 82, 120, 160), yticks=(0, 0.2, 0.4), over=0.15)
    g.curve(tuple(zip(*a)), color=WAY, width=1.5)
    g.curve(tuple(zip(*b)), color=ENERGY, width=1.5, dash="dashed")
    c.segment(g(82, 0), g(82, 0.293), color=GREY, width=0.8, dash="dashed")
    words(c, 7.3, 6.1, "share kept for two units", pos="right")
    words(c, *g(38, 0.43), "A", color=WAY)
    words(c, *g(146, 0.47), "B", color=ENERGY)
    words(c, 3.6, 0.4, "units in B")
    words(c, 10.3, 0.4, "units in B")
