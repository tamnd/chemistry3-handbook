"""M1, Chapter 6, fig:gel-test-with-a-stiff-partner. A flexible and a stiff partner."""

from _m1_06 import ONE, TWO, critical, dot, graph, page, words

from chb.figlib import FULL, figure


@figure("m1-06-test-with-a-stiff-partner", size=(FULL, 2.4), kind="graph",
        alt="Conversion at the gel point from 0.5 to 0.7 for two partners. The flexible one has about 0.65 and the stiff one about 0.59. A line at 0.593 shows the count.")
def test_with_a_stiff_partner(c):
    page(c, FULL, 2.4)
    f = graph(c, (0, 3), (0.5, 0.7), (1.6, 0.95, 9.7, 5.3), [], [0.5, 0.55, 0.6, 0.65, 0.7], "", "conversion at the gel point", yl=["0.50", "0.55", "0.60", "0.65", "0.70"])
    line = critical(3.84, 1)
    c.segment(f(0, line), f(3, line), color=ONE, width=1.8, dash="dashed")
    words(c, 9.85, f(0, line)[1], "count: 0.593", ONE, "right")
    for x, v, says in ((0.8, 0.65, "short flexible partner"), (2.2, 0.59, "stiff partner")):
        dot(c, f(x, v), "square", TWO, 0.13)
        words(c, f(x, 0)[0], 0.5, says)
    words(c, *f(0.92, 0.65), "about 0.65", TWO, "right")
    words(c, *f(2.2, 0.572), "about 0.59", TWO)
    words(c, 9.85, f(0, 0.65)[1], "squares: measured", TWO, "right")
