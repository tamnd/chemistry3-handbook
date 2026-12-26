"""T2, Chapter 4, fig:mfx-error-volume-law. The volume of a drop: a fixed share in each second against the square law."""

from _t2 import MARK, MOLECULES, SUGAR, page, says, words
from _t2_04 import graph, math

from chb.figlib import FULL, figure


@figure("t2-04-error-volume-law", size=(FULL, 2.7), kind="graph",
        alt="Two curves of the volume from 1. The wrong one falls ever more slowly and never reaches zero. The square law reaches "
            "zero at 1, the life of the drop.")
def views(c):
    page(c, FULL, 2.7)
    g = graph(c, (1.6, 1.5, 9.4, 5.8), (0, 2), (0, 1), [0, 0.5, 1, 1.5, 2], [0, 0.5, 1], "time, in lives of the drop", "volume")
    c.path([g(k / 50, math.exp(-1.5 * k / 50)) for k in range(101)], color=SUGAR, width=1.8, dash="dashed")
    c.path([g(k / 100, (1 - k / 100) ** 1.5) for k in range(101)], color=MOLECULES, width=2.2)
    c.circle(g(1, 0), 0.1, fill=MOLECULES, color=MOLECULES, layer=MARK)
    words(c, *g(1.05, 0.38), "the wrong idea: no end", pos="right", colour=SUGAR)
    words(c, *g(0.62, 0.62), "the square law: it ends here", pos="right", colour=MOLECULES)
    c.arrow(g(1.0, 0.55), g(1.0, 0.06), color=MOLECULES, width=0.9)
    says(c, 13.2, 0.4, "computed")
