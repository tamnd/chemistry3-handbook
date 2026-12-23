"""P4, Chapter 14, fig:osc-check-cycle. Two mixtures of a model, two starts each."""

from _p4_14 import FULL, GREY, HIDDEN, field, frame, lotka, noyes, page, trace, walk

from chb.figlib import figure

ONE = (lotka(1.3, 1, 30), lotka(3.2, 1, 30))
TWO = (noyes(1.4, 0.03, 0.02, 30), walk(field(1.4), (0.0016, 0.5), 30, 2e-4, 10))


@figure("p4-14-check-limit-cycle", size=(FULL, 2.3), kind="graph",
        alt="Two graphs of a signal against the time, each with two curves for two starts. In mixture 1 one curve has small waves and the other has "
            "large waves, from the first to the last. In mixture 2 the curves differ at the start and have waves of the same height and distance later.")
def two(c):
    page(c, FULL, 2.3)
    for x, words, runs, i, top in ((0.7, "mixture 1", ONE, 1, 3.6), (7.5, "mixture 2", TWO, 2, 0.55)):
        f = frame(c, (0, 30), (0, top), (x, 0.9, x + 5.4, 4.5))
        f.axes("t", "\\text{signal}", "", "", xticks=(), yticks=(), over=0.15)
        for run, colour, w in zip(runs, (GREY, HIDDEN), (1.0, 1.5), strict=True):
            trace(c, f, [r[0] for r in run[::5]], [r[i] for r in run[::5]], color=colour, width=w)
        c.text((x + 2.8, 5.4), words, pos="center")
