"""O3, Chapter 9, fig:cuh-check-wide-or-narrow. Three runs with a ratio that stays, one that falls, and one with a single point."""

from _o3_09 import INKS, PA, PB, graph, measured, model, page, ratio, run, say, shares

from chb.figlib import FULL, figure


@figure("o3-09-check-wide-or-narrow", size=(FULL, 2.6), kind="graph",
        alt="A graph of the ratio P B to P A in three runs against time. Run U has five points at 6.0. Run V falls from 8 over 5.2, 3.1 "
            "and 1.8 to 1.2. Run W has one point at the end, at 3.4.")
def views(c):
    page(c, FULL, 2.6)
    f = graph(c, (1.5, 1.3, 10.0, 5.5), (0, 100), (0, 10), "time, minutes", "ratio " + PB + " : " + PA + " so far", (0, 20, 40, 60, 80, 100), (0, 2, 4, 6, 8, 10))
    for x, y in zip((5, 25, 45, 65, 90), (6.0, 6.1, 5.9, 6.0, 6.0), strict=True):
        measured(c, *f(x, y), colour=INKS[0], r=0.1)
    for x, y in zip((5, 25, 45, 65, 90), (8.0, 5.2, 3.1, 1.8, 1.2), strict=True):
        p = f(x, y)
        c.path([(p[0] - 0.1, p[1] - 0.1), (p[0] + 0.1, p[1] - 0.1), (p[0] + 0.1, p[1] + 0.1), (p[0] - 0.1, p[1] + 0.1)], closed=True, color=INKS[1], fill="white", width=1.2)
    p = f(90, 3.4)
    c.path([(p[0] - 0.13, p[1] - 0.1), (p[0] + 0.13, p[1] - 0.1), (p[0], p[1] + 0.14)], closed=True, color=INKS[2], fill=INKS[2], width=1.0)
    for y, t, ink in ((6.0, "run U", INKS[0]), (3.4, "run W, one sample", INKS[2]), (1.2, "run V", INKS[1])):
        say(c, 10.2, f(0, y)[1], t, pos="right", color=ink)
    say(c, 10.2, 5.2, "shares B : A = 1 : 4", pos="right")
    say(c, 10.2, 4.75, "in all three runs", pos="right")
    model(c, 13.3, 0.25)
