"""P6, Chapter 7, fig:keq-why-apart. The price in units of RT and the logarithm of the number of states."""

from _p6_07 import ENERGY, FULL, GREY, I_BOND, MANY, MARK, R, SMALL, curve, graph, i_states, log, page, words

from chb.figlib import figure


def price(t):
    return I_BOND / (R * t)


def number(t):
    return log(i_states(t))


@figure("p6-07-why-hot-things-fall-apart", size=(FULL, 2.8), kind="graph",
        alt="Temperature from 600 to 2000 kelvin, a number from 0 to 30. The price of the bond in units of RT falls from 29.8 to 8.9. The logarithm "
            "of the number of states stays near 12. The lines cross at 1450 kelvin, where K is 1.")
def f(c):
    page(c, FULL, 2.8)
    lo, hi = 1000, 2000
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if price(mid) > number(mid) else (lo, mid)
    assert 1445 < lo < 1455 and f"{price(600):.1f} {number(600):.1f} {number(1600):.1f}" == "29.8 11.8 12.4", lo
    g = graph(c, (1.6, 1.35, 12.9, 6.2), (600, 2000), (0, 30), [600, 800, 1000, 1200, 1400, 1600, 1800, 2000], [0, 10, 20, 30], "$T$ / K",
              "a number without unit")
    curve(c, g, price, 600, 2000, ENERGY, "the price, $D_0/(RT)$", (860, 23), width=1.8)
    curve(c, g, number, 600, 2000, MANY, r"$\ln$ of the number of states", (620, 9.6), dash="dashed", width=1.8)
    c.circle(g(lo, price(lo)), 0.1, color="ink", fill="white", width=1.3, layer=MARK)
    words(c, *g(lo, price(lo) + 3), "$K = 1$ at 1450 K", pos="right")
    words(c, *g(700, 5), "whole molecules", pos="right", size=SMALL, color=GREY)
    words(c, *g(1960, 5), "free atoms", pos="left", size=SMALL, color=GREY)
