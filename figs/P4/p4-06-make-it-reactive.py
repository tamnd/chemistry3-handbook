"""P4, Chapter 6, fig:nev-make-it-reactive. The still picture of interactive/make-it-reactive: the second step has 5 per hour."""

from _p4_06 import FORMED, FULL, HIDDEN, USED, course, frame, page, top, when

from chb.figlib import figure

R = 5
assert round(100 * top(R), 1) == 13.4 and round(when(R), 2) == 0.40


@figure("p4-06-make-it-reactive", size=(FULL, 2.6), kind="graph",
        alt="A, B and C against the time from 0 to 4 hours for a second constant of 5 per hour. B has its top of 0.134 at 0.40 hours. Two thin curves "
            "show B for the constants 2 and 20: the first is higher and later, the second lower and earlier.")
def reactive(c):
    page(c, FULL, 2.6)
    f = frame(c, (0, 4), (0, 1.0), (1.0, 0.9, 12.4, 5.7))
    f.axes("t", "\\text{part of the start}", "h", "", xticks=range(5), yticks=(0, 0.25, 0.5, 0.75, 1), yticklabels=["0", "0.25", "0.5", "0.75", "1"],
           over=0.3)
    f.curve(lambda t: course(1, 0, R, t)[0], 0, 4, color=USED)
    f.curve(lambda t: course(1, 0, R, t)[2], 0, 4, color=FORMED)
    f.curve(lambda t: course(1, 0, R, t)[1], 0, 4, color=HIDDEN, width=1.9)
    for r in (2, 20):
        f.curve(lambda t, r=r: course(1, 0, r, t)[1], 0, 4, color=HIDDEN, width=0.6, dash="dashed")
    c.point(f(when(R), top(R)), color=HIDDEN, r=2.6)
    c.label(f(when(2), top(2)), "k_2 = 2", pos="above right", gap=2, color=HIDDEN)
    low = f(0.5, course(1, 0, 20, 0.5)[1])
    c.segment((low[0], low[1] - 0.05), (low[0], 0.62), color=HIDDEN, width=0.5)
    c.label((low[0], 0.62), "k_2 = 20", pos="below", gap=1, color=HIDDEN)
    c.label(f(3.4, course(1, 0, R, 3.4)[2]), "\\mathrm{C}", pos="below", gap=4, color=FORMED)
    c.label(f(0.25, course(1, 0, R, 0.25)[0]), "\\mathrm{A}", pos="above right", gap=2, color=USED)
