"""M1, Chapter 9, fig:cop-runs-of-one-kind. The share of the runs of each length when the end A takes A in 80 of 100 cases."""

from _m1_09 import GREY, ONE, TWO, graph, page, tint, words
from chb.figlib import FULL, figure


@figure("m1-09-runs-of-one-kind", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="Bars for the length of a run of A from 1 to 20. One unit has 20 of 100 runs, and each next bar is four fifths of the one before. The mean run of five units is marked.")
def runs_of_one_kind(c):
    page(c, FULL, 2.85)
    f = graph(c, (0, 21), (0, 24), (1.4, 1.25, 9.0, 6.1), [1, 5, 10, 15, 20], [0, 5, 10, 15, 20], "units in the run", "of 100 runs of A")
    for n in range(1, 21):
        v = 20 * 0.8 ** (n - 1)
        c.polygon([f(n - 0.36, 0), f(n + 0.36, 0), f(n + 0.36, v), f(n - 0.36, v)], fill=tint(ONE, 0.55), color=ONE, width=0.8)
    c.segment(f(5, 0), f(5, 19), color=TWO, width=1.5, dash="dashed")
    words(c, f(5, 0)[0] + 0.15, f(0, 18)[1], "mean 5", pos="right", colour=TWO)
    words(c, 9.4, 5.3, "after each A:", pos="right")
    words(c, 9.4, 4.85, "80 of 100 go on,", pos="right")
    words(c, 9.4, 4.4, "20 of 100 end the run", pos="right")
    words(c, 9.4, 3.2, "model pair, equal amounts", pos="right", colour=GREY)
