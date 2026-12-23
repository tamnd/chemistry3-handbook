"""P4, Chapter 6, fig:nev-hidden-curve. A, B and C for the ratio 10, and B once more, ten times as high."""

from _p4_06 import FORMED, FULL, HIDDEN, USED, course, frame, page, top, when

from chb.figlib import figure

R = 10
assert round(top(R), 3) == 0.077 and round(when(R), 2) == 0.26


@figure("p4-06-hidden-curve", size=(FULL, 2.7), kind="graph",
        alt="Concentration as a part of the start against time from 0 to 4 hours. A falls, C rises. B stays below 0.08. A broken line shows "
            "B ten times as high: it rises steeply to 0.77 at 0.26 hours and then falls close to A.")
def curve(c):
    page(c, FULL, 2.7)
    f = frame(c, (0, 4), (0, 1.0), (1.0, 0.9, 12.4, 6.0))
    f.axes("t", "\\text{part of the start}", "h", "", xticks=range(5), yticks=(0, 0.25, 0.5, 0.75, 1), yticklabels=["0", "0.25", "0.5", "0.75", "1"],
           over=0.3)
    f.curve(lambda t: course(1, 0, R, t)[0], 0, 4, color=USED)
    f.curve(lambda t: course(1, 0, R, t)[2], 0, 4, color=FORMED)
    f.curve(lambda t: course(1, 0, R, t)[1], 0, 4, color=HIDDEN, width=1.7)
    f.curve(lambda t: 10 * course(1, 0, R, t)[1], 0, 4, color=HIDDEN, width=0.9, dash="dashed")
    c.point(f(when(R), top(R)), color=HIDDEN, r=2.4)
    c.label(f(when(R), top(R)), "0.077", pos="above right", gap=3, color=HIDDEN, tick=True)
    c.label(f(3.4, course(1, 0, R, 3.4)[2]), "\\mathrm{C}", pos="below", gap=4, color=FORMED)
    c.label(f(1.25, course(1, 0, R, 1.25)[0]), "\\mathrm{A}", pos="below left", gap=3, color=USED)
    c.label(f(2.0, course(1, 0, R, 2.0)[1]), "\\mathrm{B}", pos="above", gap=2, color=HIDDEN)
    c.text(f(1.35, 10 * course(1, 0, R, 1.35)[1]), "B, ten times as high", pos="above right", gap=3, color=HIDDEN)
