"""A3, Chapter 5, fig:glw-share. The missing share against the absorbance, both axes in tens."""

from _a3_05 import ANALYTE, FULL, ball, graph, log, log10, page, whole, words

from chb.figlib import figure


@figure("a3-05-share-against-absorbance", size=(FULL, 3.0), kind="graph",
        alt="A graph with both axes in powers of ten, the absorbance from 0.0001 to 2 and the missing share from 0.02 percent "
            "to 100 percent. The curve is straight up to about 0.1 and lies on a dashed line there. Then it bends and stays "
            "under 100 percent, while the dashed line goes on. Three points are marked, 0.23 percent at 0.001, 2.3 percent at "
            "0.01 and 21 percent at 0.1.")
def fig(c):
    page(c, FULL, 3.0)
    f = graph(c, (1.7, 1.35, 12.9, 6.5), (-4, 0.4), (-2, 2.2), (-4, -3, -2, -1, 0), (-2, -1, 0, 1, 2), "absorbance", "light that is missing / \\%",
              xticklabels=("0.0001", "0.001", "0.01", "0.1", "1"), yticklabels=("0.01", "0.1", "1", "10", "100"))
    f.curve(lambda x: 2 + log10(whole(10 ** x)), -4, 0.4, color=ANALYTE, width=2.0)
    f.curve(lambda x: 2 + x + log10(log(10)), -4, -0.17, color="ink", width=1.0, dash="dashed")
    for x, s in ((-3, "0.23 \\%"), (-2, "2.3 \\%"), (-1, "21 \\%")):
        y = 2 + log10(whole(10 ** x))
        ball(c, *f(x, y), 0.1)
        words(c, f(x, y)[0] + 0.25, f(x, y)[1] - 0.3, s, pos="right", color=ANALYTE)
    assert (round(100 * whole(0.001), 2), round(100 * whole(0.01), 2), round(100 * whole(0.1), 1)) == (0.23, 2.28, 20.6)
    words(c, f(-0.55, 2)[0], f(0, 2.06)[1], "$2.303\\,A$", pos="left")
    words(c, f(0.4, 2)[0], f(0, 0.72)[1], "no cup takes more than all", pos="left", color="mutedtext")
