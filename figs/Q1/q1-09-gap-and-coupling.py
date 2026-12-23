"""Q1, Chapter 9, fig:nud-gap. The shift of the lower of two levels against their distance, in second order and exactly."""

from _q1_09 import GREY, INK, NEAR, PLUS, TOTAL, frame, line, math, page, text

from chb.figlib import figure

H = 2.8
exact = lambda d: math.sqrt(d * d / 4 + 1) - d / 2                 # in units of the coupling b
assert round((1 / 4) / exact(4) - 1, 2) == 0.06 and exact(0) == 1


@figure("q1-09-gap-and-coupling", size=(NEAR, H), kind="graph",
        alt="A graph of the shift against the distance of the levels, both in units of the coupling b. The curve of the second order runs up without end when the distance goes to zero. The exact curve ends at 1. From a distance of 4 on the two are nearly one line.")
def gap(c):
    page(c, NEAR, H)
    f = frame(c, (0, 8), (0, 2), (1.5, 1.1, 10.6, 6.2))
    f.axes("D/b", r"\mathrm{shift}/b", xticks=range(9), yticks=[0, 0.5, 1, 1.5, 2], over=0.2)
    line(c, f, lambda d: 1 / d, 0.5, 8, PLUS, 1.6, "dashed")
    line(c, f, exact, 0, 8, TOTAL, 2.0)
    text(c, *f(0.62, 1.6), "second order, $b/D$", PLUS, "right", gap=4)
    text(c, *f(1.0, 0.45), "exact", TOTAL, "below left", gap=1)
    c.segment(f(4, 0), f(4, 0.85), color=GREY, width=0.8, dash="dotted")
    text(c, *f(4, 0.85), "6 percent apart", INK, "above", gap=2)
