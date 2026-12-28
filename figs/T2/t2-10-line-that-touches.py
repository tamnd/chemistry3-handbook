"""T2, Chapter 10, fig:abx-line-that-touches. Four washes with less and less water."""

from _t2 import GREY, MARK, MOLECULES, STILL, WRONG, cross, page, words
from _t2_10 import K, LEAST, graph

from chb.figlib import FULL, figure


@figure("t2-10-line-that-touches", size=(FULL, 3.4), kind="graph",
        alt="A graph with a straight line of agreement and four operating lines that start at the same point. With 2.0 mol of water "
            "for each mole of gas the line is steep, with 1.7 flatter, with 1.14 it touches the agreement, and with 0.8 it crosses "
            "it.")
def views(c):
    page(c, FULL, 3.4)
    g = graph(c, (1.5, 1.5, 9.4, 7.3), (0, 2), (0, 2.2), [0, 0.5, 1, 1.5, 2], [0, 0.5, 1, 1.5, 2], "share in the water in percent", "share in the gas in percent")
    c.path([g(0, 0), g(1.83, K * 1.83)], color=MOLECULES, width=2.2)
    c.segment(g(0, 2), g(2, 2), color=GREY, width=0.9, dash="dashed")
    words(c, *g(0.02, 2.09), "gas that comes in", pos="right", colour=GREY)
    for m, dash, w, col in ((2.28, "solid", 1.4, STILL), (1.71, "solid", 1.4, STILL), (LEAST, "solid", 2.2, STILL), (0.8, "dashed", 1.6, WRONG)):
        xe = min(1.9 / m, 1.95)
        c.path([g(0, 0.1), g(xe, 0.1 + m * xe)], color=col, width=w, dash=dash)
    c.circle(g(1.9 / LEAST, 2), 0.11, fill=WRONG, color=WRONG, layer=MARK)
    c.circle(g(0, 0.1), 0.09, fill=STILL, color=STILL, layer=MARK)
    words(c, 9.75, 7.2, ["1.14 mol: touches,", "no end"], pos="right", colour=STILL)
    c.segment((9.65, 7.2), (g(1.9 / LEAST, 2)[0] + 0.15, g(1.9 / LEAST, 2)[1] + 0.05), color=GREY, width=0.6)
    words(c, 9.75, 5.4, ["0.8 mol:", "would cross"], pos="right", colour=WRONG)
    words(c, 9.75, 6.3, "agreement", pos="right", colour=MOLECULES)
    words(c, *g(0.52, 1.72), "2.28", colour=STILL)
    words(c, *g(1.18, 1.72), "1.71", colour=STILL)
