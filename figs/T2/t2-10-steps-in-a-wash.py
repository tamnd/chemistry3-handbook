"""T2, Chapter 10, fig:abx-steps-in-a-wash. The wash with 1.5 times the least water as steps between the line and the curve."""

from _t2 import GREY, MARK, MOLECULES, STILL, page, stage, words
from _t2_10 import K, LEAST, graph, left

from chb.figlib import FULL, figure

LG = 1.5 * LEAST
LIST, y = [], 0.1
for _ in range(6):
    LIST.append((y / K, y, 0.1 + LG * y / K))
    y = LIST[-1][2]
assert all(abs(q[1] - v) < 6e-4 for q, v in zip(LIST, (0.1, 0.242, 0.446, 0.735, 1.147, 1.735), strict=True)) and round(LIST[-1][2], 2) == 2.57


@figure("t2-10-steps-in-a-wash", size=(FULL, 3.5), kind="graph",
        alt="A graph with a straight line of agreement and an operating line above it. Six steps lead from the lower left, where "
            "the gas leaves with 0.1 percent, up to the gas that comes in with 2 percent. The sixth step goes past the end.")
def views(c):
    page(c, FULL, 3.5)
    g = graph(c, (1.6, 1.5, 9.8, 7.6), (0, 1.6), (0, 2.6), [0, 0.5, 1, 1.5], [0, 0.5, 1, 1.5, 2, 2.5], "share in the water in percent", "share in the gas in percent")
    c.path([g(0, 0), g(1.6, 1.6 * K)], color=MOLECULES, width=1.8)
    c.path([g(0, 0.1), g(1.9 / LG, 2)], color=STILL, width=1.8)
    c.path([g(1.9 / LG, 2), g(2.5 / LG, 2.6)], color=STILL, width=1.0, dash="dashed")
    c.segment(g(0, 2), g(1.6, 2), color=GREY, width=0.9, dash="dashed")
    words(c, *g(0.03, 2.1), "gas that comes in", pos="right", colour=GREY)
    pts = [g(0, 0.1)]
    for x, y, up in LIST:
        pts += [g(x, y), g(x, up)]
    c.path(pts, color="ink", width=1.3)
    for i, (x, y, up) in enumerate(LIST):
        if i > 1:
            words(c, *(g(x, y) + (0.22, -0.2)), str(i + 1))
    c.circle(g(0, 0.1), 0.09, fill="ink", color="ink", layer=MARK)
    c.circle(g(1.9 / LG, 2), 0.09, fill=STILL, color=STILL, layer=MARK)
    c.segment((0.0 + 10.1, 6.9), (10.7, 6.9), color=STILL, width=1.8)
    words(c, 10.8, 6.9, "operating line", pos="right", colour=STILL)
    c.segment((10.1, 6.3), (10.7, 6.3), color=MOLECULES, width=1.8)
    words(c, 10.8, 6.3, "agreement", pos="right", colour=MOLECULES)
    words(c, 10.1, 3.0, ["stage 1 is at the top", "of the tower,", "here at the lower left"], pos="right")
