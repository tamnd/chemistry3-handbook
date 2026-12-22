"""F1, Chapter 7, fig:req-predict-frame. Empty axes for the drawing of the reader."""

from _f1_07 import A, B, C

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-07-predict-frame", size=(FULL, 2.5), kind="graph",
        alt="Empty axes with a grid, time to the right and amount upward. A point for A stands at the top of the left axis, and "
            "the points for B and C stand together at zero.")
def predict_frame(c):
    f = ph.Frame(c, (0, 10), (0, 1), box=(0, 0, 15.5, 6.6))
    for i in range(1, 11):
        c.segment(f(i, 0), f(i, 1), color="muted", width=0.3)
        c.segment(f(0, i / 10), f(10, i / 10), color="muted", width=0.3)
    f.axes("t", "", "", "", xticks=(), yticks=(), over=0.4)
    for y, words in ((0, "0"), (0.5, "half"), (1, "all")):
        c.text(f(0, y), words, pos="left", gap=6)
    c.points([f(0, 1)], color=A, r=3.4)
    c.points([f(0, 0)], color=B, r=3.4)
    for y0, y1, x1 in ((0.915, 0.985, 2.05), (0.115, 0.185, 2.35), (0.015, 0.085, 2.35)):          # paper behind the three names
        c.polygon([f(0.22, y0), f(x1, y0), f(x1, y1), f(0.22, y1)], fill="white", color="none", width=0)
    for y, colour, words in ((0.95, A, "A starts here"), (0.15, B, "B starts at zero"), (0.05, C, "C starts at zero")):
        c.text(f(0.25, y), words, pos="right", gap=0, color=colour)
    c.view(-1.8, 18.8, -0.7, 7.2)
