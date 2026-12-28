"""T2, Chapter 10, fig:abx-check-direction. Four points and the curve of the agreement, for a check question."""

from _t2 import MARK, MOLECULES, page, says, words
from _t2_10 import graph

from chb.figlib import FULL, figure

f = lambda x: 3.0 * x / (1 + 0.35 * x)


@figure("t2-10-check-direction", size=(FULL, 2.9), kind="graph",
        alt="A graph with a rising curve of the agreement and four points. Point A lies far above the curve, B below it, C on it, "
            "and D above it.")
def views(c):
    page(c, FULL, 2.9)
    g = graph(c, (2.2, 1.4, 10.2, 5.9), (0, 2), (0, 4), [0, 0.5, 1, 1.5, 2], [0, 1, 2, 3, 4], "share in the liquid in percent", "share in the gas in percent")
    c.path([g(j / 30, f(j / 30)) for j in range(61)], color=MOLECULES, width=2.0)
    words(c, 10.45, 5.3, ["agreement"], pos="right", colour=MOLECULES)
    for n, x, y in (("A", 0.4, 2.6), ("B", 1.3, 1.3), ("C", 1.0, f(1.0)), ("D", 1.45, 3.6)):
        c.circle(g(x, y), 0.1, fill="#FFFFFF", color="ink", width=1.4, layer=MARK)
        words(c, g(x, y)[0] + 0.35, g(x, y)[1] - (0.12 if n != "C" else 0.22), n)
    says(c, 13.3, 0.3, "invented numbers")
