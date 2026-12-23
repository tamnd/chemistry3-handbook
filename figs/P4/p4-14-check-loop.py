"""P4, Chapter 14, fig:osc-check-loop. One loop of Lotka with four marks."""

from _p4_14 import FULL, HIDDEN, frame, once, page

from chb.figlib import figure

RUN, PERIOD = once(3)


@figure("p4-14-check-loop", size=(FULL, 2.6), kind="graph",
        alt="One closed loop in a map with x and y as axes, with arrows against the clock and four marks. P is at the right end, where x is largest. Q "
            "is at the top, where y is largest. R is at the left end, where x is smallest. S is at the bottom, where y is smallest.")
def loop(c):
    page(c, FULL, 2.6)
    f = frame(c, (0, 4), (0, 3.4), (3.4, 1.0, 10.2, 6.0))
    f.axes("x", "y", "", "", xticks=(0, 1, 2, 3, 4), yticks=(0, 1, 2, 3), over=0.15)
    pts = f.pts([r[1] for r in RUN], [r[2] for r in RUN])
    c.curve(pts, color=HIDDEN, width=1.6)
    for k in (0.09, 0.62):
        i = int(k * len(pts))
        c.path([pts[i], pts[i + 40]], color=HIDDEN, width=1.6, arrow="->")
    n = len(RUN) - 1
    marks = {"P": max(range(n), key=lambda i: RUN[i][1]), "Q": max(range(n), key=lambda i: RUN[i][2]), "R": min(range(n), key=lambda i: RUN[i][1]),
             "S": min(range(n), key=lambda i: RUN[i][2])}
    for (name, i), pos in zip(marks.items(), ("right", "above", "right", "above"), strict=True):
        c.point(pts[i], color=HIDDEN, r=2.6)
        c.text(pts[i], name, pos=pos, gap=5)
    c.point(f(1, 1), r=2.0, hollow=True)
