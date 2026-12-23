"""P4, Chapter 14, fig:osc-loops. The loops of Lotka, one for each start."""

from _p4_14 import GREY, HIDDEN, WIDE, frame, once, page

from chb.figlib import figure

PERIOD = {1.05: "6.28", 2: "6.61", 3: "7.26", 4: "8.06"}


@figure("p4-14-loops-of-lotka", size=(WIDE, 3.2), kind="graph",
        alt="A map with x and y as axes. Four closed loops lie inside each other round the point (1, 1). The smallest is nearly a circle, the largest "
            "has the shape of a rounded triangle that hugs both axes. Arrows run against the clock. The loops carry their periods: 6.28, 6.61, 7.26 and 8.06.")
def loops(c):
    page(c, WIDE, 3.2)
    f = frame(c, (0, 5), (0, 4.4), (1.5, 1.0, 9.6, 7.5))
    f.axes("x", "y", "", "", xticks=(0, 1, 2, 3, 4), yticks=(0, 1, 2, 3, 4), over=0.2)
    for x0, words in PERIOD.items():
        run, period = once(x0)
        assert f"{period:.2f}" == words
        pts = f.pts([r[1] for r in run], [r[2] for r in run])
        c.curve(pts, color=HIDDEN, width=1.3)
        if x0 > 1.5:
            c.point(f(x0, 1), color=HIDDEN, r=2.0)
            i = len(run) // 14
            c.path([pts[i], pts[i + 40]], color=HIDDEN, width=1.3, arrow="->")
            c.label(f(x0, 1), words, pos="right", gap=4)
    c.label(f(1.12, 0.68), "6.28", pos="center", color=GREY)
    c.text(f(3.75, 3.9), "numbers: one round", pos="center", color="muted")
