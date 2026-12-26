"""T2, Chapter 9, fig:dst-close-pairs. The fewest stages against alpha, with a wall at 1."""

from _t2 import hatch, says
from _t2_09 import FULL, MOLECULES, dot, graph, minimum_stages, page, words

from chb.figlib import figure

POINTS = [(a, minimum_stages(alpha=a)) for a in (1.05, 1.2, 1.5, 2.5, 5)]
assert [round(n, 1) for _, n in POINTS] == [120.7, 32.3, 14.5, 6.4, 3.7]


@figure("t2-09-close-pairs", size=(FULL, 3.3), kind="graph",
        alt="A curve that comes down from a wall at alpha 1. At 1.05 it needs 121 stages, at 1.2 it needs 32, at 1.5 it needs 14.5, at 2.5 it "
            "needs 6.4 and at 5 it needs 3.7.")
def views(c):
    page(c, FULL, 3.3)
    g = graph(c, (1.6, 1.4, 12.4, 7.1), (0.6, 5.2), (0, 130), [1, 2, 3, 4, 5], [0, 25, 50, 75, 100, 125], r"$\alpha$", "fewest stages")
    hatch(c, g(0.6, 0)[0], g(0, 0)[1], g(1, 0)[0], g(0, 130)[1])
    c.path([g(a, minimum_stages(alpha=a)) for a in [1.047 + 0.002 * k for k in range(80)] + [1.21 + 0.02 * k for k in range(200)]],
           color=MOLECULES, width=1.8)
    for (a, n), t in zip(POINTS, ("121", "32", "14.5", "6.4", "3.7"), strict=True):
        dot(c, g(a, n))
        words(c, g(a, n)[0] + 0.15, g(a, n)[1] + 0.25, f"$\\alpha = {a:g}$: {t}" if a < 2 else t, pos="right")
    words(c, *g(2.2, 100), ["wall at 1: the vapour is", "no richer than the liquid"], pos="right", colour="#8F5B00")
    c.segment(g(2.15, 101), g(1.02, 101), color="#8F5B00", width=0.7)
    says(c, 12.6, 7.6, "computed")
