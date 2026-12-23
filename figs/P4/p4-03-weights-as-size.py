"""P4, Chapter 3, fig:hon-weights-as-size. Each reading of run 26 as large as its earned weight."""

from _p4_03 import C26, FULL, HIDDEN, T26, USED, WLINE, frame, lines, math, page

from chb.figlib import figure

W = C26 ** 2 / (C26 ** 2).sum()
assert round(100 * W[:6].sum()) == 78 and round(100 * W[-4:].sum()) == 1


@figure("p4-03-weights-as-size", size=(FULL, 2.6), kind="graph",
        alt="ln c against the time for run 26, on a line that falls. The area of each dot is its weight. The first six dots are large and hold 78 "
            "percent of the weight, the last four are tiny and hold 1 percent, and a ring marks the last one.")
def sizes(c):
    page(c, FULL, 2.6)
    f = frame(c, (0, 40), (2, 6), (0.95, 0.95, 12.1, 5.8))
    f.axes("t", "\\ln c", "min", "", xticks=(0, 10, 20, 30, 40), yticks=(2, 3, 4, 5, 6), over=0.25)
    c.segment(f(0, WLINE.a), f(39.5, WLINE.a + 39.5 * WLINE.b), color=HIDDEN, width=0.9)
    for t, y, w in zip(T26, C26, W, strict=True):
        c.point(f(t, math.log(y)), color=USED, r=6.6 * math.sqrt(w / W[0]))
    c.circle(f(38, math.log(C26[-1])), 0.2, width=0.9)
    lines(c, *f(9.6, 5.45), "first six dots:", "78 percent of the weight", color=USED)
    lines(c, *f(27.5, 4.15), "last four dots:", "1 percent", color="muted")
