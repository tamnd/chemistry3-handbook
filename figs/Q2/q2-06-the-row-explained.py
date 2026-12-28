"""Q2, Chapter 6, fig:ens-the-row. The misfit of butane: as it is, with the mixing rule, and with three shapes in place of one."""

from _q2_06 import FULL, GREY, HYBRID, SMALL, TURN, figure, gauche, graph, page, rect, solid, words
from _q2_06_runs import butane

H = 3.2
SUMS, BOOK = butane(), 310.02
BARS = (("one shape", "spring", SUMS["spring"][0]), ("one shape", "mixing rule", SUMS["mixed"][0]), ("three shapes", "spring", SUMS["spring"][3]), ("three shapes", "mixing rule", SUMS["mixed"][3]))


@figure("q2-06-the-row-explained", size=(FULL, H), kind="graph",
        alt="ALT")
def f(c):
    page(c, H)
    g = graph(c, (1.5, 1.8, 8.6, 7.0), (0, 4), (-12, 4), [], [-12, -8, -4, 0, 4], "", "computed minus table, in J/(mol K)")
    c.segment(g(0, 0), g(4, 0), width=1.2)
    for i, (shape, rule, v) in enumerate(BARS):
        a, b = g(i + 0.2, 0), g(i + 0.8, v - BOOK)
        color = HYBRID if i < 2 else TURN
        rect(c, a[0], min(a[1], b[1]), b[0], max(a[1], b[1]), color=color, fill=color, k=0.7, width=0.8)
        words(c, (a[0] + b[0]) / 2, b[1] + (-0.27 if v < BOOK else 0.27), f"{v - BOOK:+.1f}".replace("-", "$-$"), size=SMALL, color=color)
        words(c, (a[0] + b[0]) / 2, 1.4, [shape, rule], size=SMALL, color=color, step=0.38)
    solid(c, "butane", 11.0, 5.6, scale=0.5, turn=8, tilt=18)
    words(c, 11.0, 4.45, "straight, 1 way", size=SMALL)
    solid(c, "butane", 11.0, 3.2, scale=0.5, turn=8, tilt=18, xyz=gauche())
    words(c, 11.0, 1.95, "bent, 2 ways", size=SMALL)
    words(c, 6.73, 0.35, "298.15 K and 1 bar, B3LYP-D4 and def2-SVP", size=SMALL, color=GREY)
