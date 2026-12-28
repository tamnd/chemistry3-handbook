"""T2, Chapter 10, fig:abx-counter-wins. What stays in the water against the number of stages, crossed and in counter-flow."""

from _t2 import MARK, MOLECULES, WRONG, page, words
from _t2_10 import graph, left, math, stages

from chb.figlib import FULL, figure

crossed = lambda n: 100 / (1 + 2 / n) ** n
assert [round(crossed(n), 1) for n in (1, 3, 5)] == [33.3, 21.6, 18.6] and round(100 * math.exp(-2), 1) == 13.5
assert [round(100 * left(2, n), 1) for n in range(1, 6)] == [33.3, 14.3, 6.7, 3.2, 1.6]


@figure("t2-10-counter-wins", size=(FULL, 3.0), kind="graph",
        alt="A graph of the share of the acid that stays in the water. Both ways begin at 33 percent with one stage. The crossed "
            "way comes to rest at 13.5 percent. The counter-flow falls to 1.6 percent with five stages and goes on falling.")
def views(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.7, 1.4, 9.6, 6.2), (0, 10), (0, 40), list(range(11)), [0, 10, 20, 30, 40], "number of stages", "share that stays, in percent")
    c.segment(g(0, 100 * math.exp(-2)), g(10, 100 * math.exp(-2)), color=WRONG, width=1.0, dash="dashed")
    for f, col, r in ((crossed, WRONG, True), (lambda n: 100 * left(2, n), MOLECULES, False)):
        c.path([g(n, f(n)) for n in range(1, 11)], color=col, width=1.4)
        for n in range(1, 11):
            c.circle(g(n, f(n)), 0.08, fill=col, color=col, layer=MARK)
    words(c, 9.9, g(0, 18.5)[1], "crossed", pos="right", colour=WRONG)
    words(c, 9.9, g(0, 12)[1], r"13.5 \%", pos="right", colour=WRONG)
    words(c, 9.9, g(0, 1.5)[1], "counter-flow", pos="right", colour=MOLECULES)
