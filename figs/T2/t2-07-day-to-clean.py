"""T2, Chapter 7, fig:hxr-day-to-clean. The mean cost of a day against the days between two cleanings."""

from _t2_07 import FULL, HEAT, MARK, RIGHT, STILL, cost, figure, graph, page, says, words


@figure("t2-07-day-to-clean", size=(FULL, 3.0), kind="graph",
        alt="Cost of a day against the days between cleanings, 0 to 40. The share of the cleaning falls like one divided by the days, the lost heat rises in a straight line, and their "
            "sum has a flat lowest place at 9 days with 89 euros. At 2 and at 40 days it is 210 euros.")
def views(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.6, 1.5, 9.3, 6.4), (0, 41), (0, 230), [0, 9, 20, 30, 40], [0, 50, 100, 150, 200], "days between two cleanings", "euros a day")
    span = lambda a, b, f: [g(a + (b - a) * i / 120, f(a + (b - a) * i / 120)) for i in range(121)]       # noqa: E731
    c.path(span(1.85, 40, lambda t: 400 / t), color=STILL, width=1.5, dash="dashed")
    c.path(span(0, 40, lambda t: 5 * t), color=HEAT, width=1.5, dash="dotted")
    c.path(span(1.95, 40, cost), color="ink", width=2.4)
    for t in (2, 9, 40):
        c.circle(g(t, cost(t)), 0.1, fill=RIGHT, color=RIGHT, width=0.5, layer=MARK)
    c.segment(g(9, 0), g(9, cost(9)), color=RIGHT, width=0.8, dash="dashed")
    words(c, *(g(9.5, 118)), "best: 89 €", pos="right", colour=RIGHT)
    words(c, 9.6, g(0, 212)[1], "the sum of both", pos="right")
    words(c, 9.6, g(0, 165)[1], "dotted: lost heat", pos="right", colour=HEAT)
    words(c, 9.6, g(0, 14)[1], "dashed: cleaning", pos="right", colour=STILL)
    says(c, 13.2, 0.25, "computed with invented prices")
