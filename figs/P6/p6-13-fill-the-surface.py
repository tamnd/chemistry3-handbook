"""P6, Chapter 13, fig:nei-fill. The still picture of the moving figure: how many places are full at half filling."""

from _p6_13 import ENERGY, FULL, MANY, SMALL, graph, page, rect, ring, words
from chb.figlib import figure


@figure("p6-13-fill-the-surface", size=(FULL, 2.75), kind="graph",
        alt="Three graphs with the share of rings with 0, 1, 2, 3 and 4 full places at half filling. For a bonus of 1: 6, 25, 38, "
            "25, 6 percent. For 3 the ends grow to 16 percent. For 9 the ends have 30 percent each and the middle 14.")
def f(c):
    page(c, FULL, 2.75)
    for i, b in enumerate((1, 3, 9)):
        x = 1.35 + 4.15 * i
        g = graph(c, (x, 1.25, x + 3.5, 5.2), (-0.6, 4.6), (0, 0.42), [0, 1, 2, 3, 4], [0, 0.1, 0.2, 0.3, 0.4] if i == 0 else [], "", "share of the rings" if i == 0 else "",
                  over=0.1)
        for n, p in enumerate(ring(1, b)):
            u, v = g(n, 0), g(n, p)
            rect(c, u[0] - 0.24, u[1], u[0] + 0.24, v[1], color=MANY, fill=MANY, k=0.35, width=0.6)
            words(c, u[0], v[1] + 0.22, f"{100 * p:.0f} \\%", size=SMALL)
        words(c, x + 1.75, 6.35, f"bonus {b}", color=ENERGY)
    words(c, 7.2, 0.4, "number of full places on the ring")
    seen_ = [[round(100 * p) for p in ring(1, b)] for b in (1, 3, 9)]
    assert seen_[0] == [6, 25, 38, 25, 6] and seen_[2][0] == 30, seen_
