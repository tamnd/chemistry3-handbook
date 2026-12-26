"""T2, Chapter 9, fig:dst-lowest-cost. The cost of tower and heat against the reflux ratio, with invented prices."""

from _t2 import hatch, says
from _t2_09 import FULL, GREY, HEAT, R0, UPPER, Column, dot, graph, least, page, words

from chb.figlib import figure

R = least()[0]
ONE = Column(R0).n * (R0 + 1)
tower_ = lambda r: Column(r).n * (r + 1) / ONE                                                     # noqa: E731
heat = lambda r: 2 * (r + 1) / (R0 + 1)                                                            # noqa: E731
BEST = min((1.12 + 0.005 * k for k in range(120)), key=lambda r: tower_(r) + heat(r))
assert 1.25 <= BEST <= 1.35 and [round(tower_(r) + heat(r), 2) for r in (1.12, 1.15, 1.2, 1.3, 1.5, 1.65, 2, 3)] == [3.23, 3.03, 2.9, 2.85, 2.91, 3.0, 3.27, 4.16]


@figure("t2-09-lowest-cost", size=(FULL, 3.4), kind="graph",
        alt="Three curves against the reflux ratio. The cost of the tower falls steeply from the wall at 1.10 and then climbs slowly. The cost "
            "of the heat climbs as a straight line. Their sum has a flat lowest point near 1.3.")
def views(c):
    page(c, FULL, 3.4)
    g = graph(c, (1.5, 1.4, 11.0, 7.3), (0.8, 3), (0, 4.6), [1, 1.5, 2, 2.5, 3], [0, 1, 2, 3, 4], "reflux ratio $R$", "cost in a year, invented units")
    hatch(c, g(0.8, 0)[0], g(0, 0)[1], g(R, 0)[0], g(0, 4.6)[1])
    rs = [1.103 + 0.0015 * k for k in range(60)] + [1.2 + 0.02 * k for k in range(91)]
    for f, ink, name in ((tower_, UPPER, "tower"), (heat, HEAT, "heat"), (lambda r: tower_(r) + heat(r), "ink", "sum")):
        c.path([g(r, f(r)) for r in rs if f(r) < 4.6], color=ink, width=1.8)
        words(c, *g(3.03, f(3)), name, pos="right", colour=ink)
    p = g(BEST, tower_(BEST) + heat(BEST))
    dot(c, p)
    c.path([g(BEST, 0), p], color=GREY, width=0.8, dash="dashed")
    words(c, *g(1.36, 3.65), ["lowest near 1.3"], pos="right")
    words(c, *g(0.95, 2.4), "wall", colour="#8F5B00")
    says(c, 13.2, 7.7, "computed, with invented prices")
