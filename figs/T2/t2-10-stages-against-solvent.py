"""T2, Chapter 10, fig:abx-stages-against-solvent. The number of stages against the flow of water, for the wash from 2 to 0.1 percent."""

from _t2 import BACK, GREY, MARK, STILL, WRONG, page, words
from _t2_10 import K, LEAST, graph, rect, stages

from chb.figlib import FULL, figure


@figure("t2-10-stages-against-solvent", size=(FULL, 3.2), kind="graph",
        alt="A graph of the number of stages against the water for each mole of gas. Near 1.14 the curve goes up without an end, "
            "and beyond 2 it is almost flat.")
def views(c):
    page(c, FULL, 3.2)
    g = graph(c, (1.7, 1.5, 11.2, 6.8), (0, 4), (0, 20), [0, 1, 2, 3, 4], [0, 5, 10, 15, 20], "moles of water for each mole of gas", "stages")
    x0, x1 = g(0, 0)[0], g(LEAST, 0)[0]
    rect(c, x0, g(0, 0)[1], x1, g(0, 20)[1], colour=None, fill=WRONG, k=0.9, width=0, layer=BACK)
    c.segment(g(LEAST, 0), g(LEAST, 20), color=WRONG, width=1.4, dash="dashed")
    words(c, (x0 + x1) / 2, 4.65, ["too little", "water"], colour=WRONG)
    xs = [m / 1000 for m in range(1000, 4001) if m / 1000 > LEAST * 1.01]
    c.path([g(x, stages(x / K)) for x in xs if stages(x / K) <= 20], color=STILL, width=2.0)
    for m, t in ((1.1, "13.6"), (1.2, "9.2"), (1.5, "5.4"), (2, "3.6"), (3, "2.5")):
        p = g(m * LEAST, stages(m * LEAST / K))
        c.circle(p, 0.08, fill=STILL, color=STILL, layer=MARK)
        words(c, p[0] + 0.15, p[1] + 0.28, t, pos="right")
    words(c, *g(2.2, 11.5), ["the bend: here", "the prices decide"], pos="right", colour=GREY)
    c.arrow(g(2.15, 11.0), g(1.75, 7.2), color=GREY, width=0.7)
