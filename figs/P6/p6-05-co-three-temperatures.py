"""P6, Chapter 5, fig:stp-co-below. The share of CO that turns with J or less at three temperatures."""

from _p6_05 import CO, ENERGY, FULL, GREY, MANY, MARK, SMALL, WAY, graph, page, shares, words

from chb.figlib import figure


@figure("p6-05-co-three-temperatures", size=(FULL, 3.1), kind="graph",
        alt="Three rising rows of points against J from 0 to 20. At 10 kelvin the share is over one half from J = 1 on, at 100 "
            "kelvin from J = 4 on and at 300 kelvin from J = 8 on. A dashed line marks one half.")
def f(c):
    page(c, FULL, 3.1)
    g = graph(c, (1.5, 1.35, 12.9, 7.4), (-0.5, 20.5), (0, 1.08), [0, 5, 10, 15, 20], [0, 0.5, 1], "$J$",
              "share with $J$ or less")
    c.segment(g(-0.5, 0.5), g(20.5, 0.5), color=GREY, width=0.9, dash="dashed")
    for t, color, first, x, y in ((10, WAY, 1, 1.75, 0.84), (100, MANY, 4, 7.1, 0.76), (300, ENERGY, 8, 11.6, 0.6)):
        p = shares(t / CO, 21)
        up = [sum(p[: j + 1]) for j in range(21)]
        assert up[first] > 0.5 > up[first - 1]
        c.path([g(j, v) for j, v in enumerate(up)], color=color, width=0.9)
        for j, v in enumerate(up):
            c.circle(g(j, v), 0.12 if j == first else 0.065, color=color, width=0.9, fill=color if j == first else "white", layer=MARK)
        words(c, *g(x, y), f"{t} K", color=color, pos="right")
    words(c, *g(20.4, 0.12), "large dots: the first level with more than one half", pos="left", size=SMALL, color=GREY)
