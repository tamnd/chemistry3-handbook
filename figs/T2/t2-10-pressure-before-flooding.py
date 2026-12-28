"""T2, Chapter 10, fig:abx-pressure-before-flooding. The pressure loss of a dry and of a wet packing, from our own model."""

from _t2 import GREY, MARK, WATER, WRONG, page, words
from _t2_10 import dry, flood, graph, left, math, wet

from chb.figlib import FULL, figure

assert [round(dry(u)) for u in (0.5, 1, 2)] == [20, 81, 325]
WET = [(u, p) for u, p, _ in wet(0.01) if u > 0.3]
END = max(WET)
CURVE = [*WET[:25], *WET[25 : WET.index(END)][::25], END]


@figure("t2-10-pressure-before-flooding", size=(FULL, 3.3), kind="graph",
        alt="A graph with both scales in steps of ten. The pressure loss for each metre of the dry tower is a straight line. The "
            "curve of the wet tower runs a little above it and then bends upward and ends at 3.0 metres in a second.")
def views(c):
    page(c, FULL, 3.3)
    lg = math.log10
    g = graph(c, (2.0, 1.5, 10.2, 6.9), (lg(0.4), lg(5)), (1, 3.5), [lg(v) for v in (0.5, 1, 2, 3, 5)], [1, 2, 3], "speed of the gas in m/s", "pressure loss in Pa for each metre", xticklabels=["0.5", "1", "2", "3", "5"], yticklabels=["10", "100", "1000"])
    c.path([g(lg(0.4 + 0.1 * i), lg(dry(0.4 + 0.1 * i))) for i in range(47)], color=GREY, width=1.8)
    c.path([g(lg(u), lg(p)) for u, p in CURVE if u >= 0.4], color=WATER, width=2.2)
    c.circle(g(lg(END[0]), lg(END[1])), 0.11, fill=WRONG, color=WRONG, layer=MARK)
    c.segment(g(lg(END[0]), 1), g(lg(END[0]), lg(END[1])), color=WRONG, width=1.0, dash="dashed")
    words(c, *(g(lg(END[0]), lg(END[1])) + (-0.25, 0.25)), "the flood", pos="left", colour=WRONG)
    words(c, *g(lg(1.05), 2.35), "with water", pos="left", colour=WATER)
    words(c, *g(lg(1.45), 1.85), "dry", pos="right", colour=GREY)
