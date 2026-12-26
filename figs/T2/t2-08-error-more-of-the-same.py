"""T2, Chapter 8, fig:eqs-error-more-of-the-same. Equal steps go through the ceiling, computed steps stay below it."""

from _t2 import HEAT, MOLECULES
from _t2_08 import MARK, TRACE, graph, page, rect, words

from chb.figlib import FULL, figure


@figure("t2-08-error-more-of-the-same", size=(FULL, 2.95), kind="graph",
        alt="Two bar graphs of the percent of A after each step. On the left, marked as the idea, the bars are 50, 71, 93 and 114 and "
            "the last one breaks through the line at 100. On the right, marked as computed, they are 50, 71, 86, 94, 97.5 and 99.")
def views(c):
    page(c, FULL, 2.95)
    F = [0, 25, 50, 75, 100]
    G = {"idea": [50 + 100 * k * (TRACE[1] - 0.5) for k in range(4)], "computed": [100 * v for v in TRACE[:6]]}
    for x, name, title, k in ((1.3, "idea", "the idea, which is wrong", HEAT), (8.0, "computed", "computed", MOLECULES)):
        v = G[name]
        g = graph(c, (x, 1.4, x + 5.0, 5.9), (-0.6, len(v) - 0.4), (0, 125), list(range(len(v))), F, "number of the step", "percent of A")
        words(c, x + 2.5, 6.95, title, colour=k)
        c.segment(g(-0.6, 100), g(len(v) - 0.4, 100), color="ink", width=1.1, dash="dashed", layer=MARK)
        for i, p in enumerate(v):
            a, b = g(i, 0), g(i, p)
            w = 0.27 if len(v) > 4 else 0.4
            rect(c, a[0] - w, a[1], a[0] + w, b[1], colour=k, fill=k, k=0.6, width=0.9)
            words(c, a[0], b[1] + (0.22 if p < 90 or p > 101 else 0.45), f"{p:.0f}" if p < 97 or p > 98 else f"{p:.1f}")
