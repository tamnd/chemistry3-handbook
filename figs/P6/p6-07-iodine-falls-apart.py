"""P6, Chapter 7, fig:keq-iodine-share. The share of split iodine molecules at three pressures."""

from _p6_07 import ENERGY, FULL, GREY, MANY, SMALL, WAY, curve, graph, page, split, words

from chb.figlib import figure


@figure("p6-07-iodine-falls-apart", size=(FULL, 2.8), kind="graph",
        alt="Temperature from 600 to 1600 kelvin, share of split molecules from 0 to 100 percent. Three lines climb from zero. At 0.01 bar the share "
            "is 27 percent at 1000 kelvin and 99 at 1600. At 0.1 bar it is 9 and 95. At 1 bar it is 3 and 67.")
def f(c):
    page(c, FULL, 2.8)
    assert [round(100 * split(t, p)) for p in (0.01, 0.1, 1) for t in (1000, 1600)] == [27, 99, 9, 95, 3, 67]
    g = graph(c, (1.6, 1.35, 12.9, 6.2), (600, 1600), (0, 100), [600, 800, 1000, 1200, 1400, 1600], [0, 25, 50, 75, 100], "$T$ / K",
              "split molecules in \\%")
    c.segment(g(600, 50), g(1600, 50), color=GREY, width=0.7, dash="dashed")
    for p, color, dash, at, name, pos in ((0.01, ENERGY, None, (1040, 62), "0.01 bar", "left"), (0.1, MANY, "dashed", (1285, 43), "0.1 bar", "right"),
                                          (1, WAY, None, (1450, 34), "1 bar", "right")):
        curve(c, g, lambda t, p=p: 100 * split(t, p), 600, 1600, color, name, at, dash=dash, width=1.8, pos=pos)
    words(c, *g(610, 54), "half of them", pos="right", size=SMALL, color=GREY)
