"""M1, Chapter 6, fig:gel-critical-against-arms. The gel point for three to eight arms."""

from _m1_06 import ONE, TWO, critical, dot, graph, page, words

from chb.figlib import FULL, figure


@figure("m1-06-critical-against-arms", size=(FULL, 2.9), kind="graph",
        alt="Conversion at the gel point against the number of arms from 3 to 8. Lower points for units that join with each other: 0.50, 0.33, 0.25, 0.20, 0.17, 0.14. Upper points with a two-armed partner: 0.71, 0.58, 0.50, 0.45, 0.41, 0.38.")
def critical_against_arms(c):
    page(c, FULL, 2.9)
    f = graph(c, (2.5, 8.5), (0, 1), (1.3, 1.25, 12.9, 6.6), range(3, 9), [0, 0.2, 0.4, 0.6, 0.8, 1], "number of arms", "conversion at the gel point")
    for n in range(3, 9):
        a, b = critical(n), critical(n, 1)
        dot(c, f(n, a), "circle", ONE, 0.12)
        dot(c, f(n, b), "square", TWO, 0.11)
        c.text(f(n, a - 0.075), f"{a:.2f}", pos="center", color=ONE, gap=0)
        c.text(f(n, b + 0.08), f"{b:.2f}", pos="center", color=TWO, gap=0)
    words(c, *f(5.0, 0.72), "with a two-armed partner, in balance", TWO, "right")
    words(c, *f(3.35, 0.09), "joined with each other", ONE, "right")
