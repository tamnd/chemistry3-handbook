"""P6, Chapter 6, fig:oph-fast-or-slow. The mixture that stays and the one that follows."""

from _p6_06 import FACTOR, FULL, GREY, SMALL, STORE, curve, follows, graph, mixed, page, points, words

from chb.figlib import figure


@figure("p6-06-fast-or-slow", size=(FULL, 3.2), kind="graph",
        alt="Heat from 0 to 2.3 R against 0 to 350 kelvin. The gas that follows: a sharp hump of 2.07 at 49 kelvin, down to 0.69 at 150, "
            "then near 1. The gas that stays rises slowly without a hump. The measured points lie on the gas that stays. From 200 "
            "kelvin on the two lines are one.")
def f(c):
    page(c, FULL, 3.2)
    g = graph(c, (1.5, 1.35, 12.9, 7.25), (0, 350), (0, 2.3), [0, 50, 100, 150, 200, 250, 300, 350], [0, 0.5, 1, 1.5, 2], "$T$ / K",
              r"$C_\mathrm{rot}\,/\,R$")
    curve(c, g, follows, 6, 350, FACTOR, "follows", (78, 1.6), width=1.8, dash="dashed")
    curve(c, g, mixed, 6, 350, STORE, "stays", (118, 0.2), width=2.2)
    points(c, g, high=350)
    best = max((follows(t / 10), t / 10) for t in range(400, 600))
    assert f"{best[0]:.2f}" == "2.07" and round(best[1]) == 49
    words(c, *g(57, 2.09), "2.07 at 49 K: nobody measured this", pos="right", size=SMALL, color=FACTOR)
    words(c, *g(230, 0.62), "dots: measured", pos="right", size=SMALL)
    words(c, *g(230, 1.13), "here the two are one", pos="right", size=SMALL, color=GREY)
