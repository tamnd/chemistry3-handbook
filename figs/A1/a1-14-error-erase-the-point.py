"""A1, Chapter 14, fig:qua-erase. One day on two sheets: a point that somebody erased, and a point with its story. The numbers are invented."""

from _a1_14 import Chart, LIMIT, RIGHT, cross, hook, page, paper, words

from chb.figlib import FULL, figure

VALUES = (0.5, -0.8, 0.2, 1.1, -0.4, -1.2, 0.7, 3.9, 0.1, -0.6)


@figure("a1-14-error-erase-the-point", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="Two sheets with the same chart of ten days. Left, with a red cross, day eight is missing and a grey smear is there. Right, with a green hook, the point of day eight is above the upper limit with a ring, and a note "
            "below it says: 8 May, a bubble in the burette, repeated the same day, inside.")
def erase(c):
    page(c, FULL, 2.45)
    for k in (0, 1):
        x = 0.1 + 6.75 * k
        paper(c, x, 0.7, 6.4, 5.4, fold=0.4, fill="#FFFEFA")
        g = Chart(c, (x + 0.35, 2.35, x + 6.05, 5.45), 10, reach=4.6)
        if k:
            g.points(VALUES, r=0.09)
            words(c, (x + 0.4, 1.75), "8 May: a bubble in the burette.", pos="right")
            words(c, (x + 0.4, 1.25), "Repeated the same day: inside. (Anna)", pos="right")
            c.arrow((g.x(8), 2.12), (g.x(8), g.y(3.9) - 0.3), color="muted", width=0.9)
        else:
            g.points(VALUES[:7], r=0.09)
            g.points(VALUES[8:], first=9, r=0.09)
            px, py = g.x(8), g.y(3.9)
            for j in range(7):
                c.segment((px - 0.4 + 0.1 * j, py - 0.22 + 0.03 * (j % 2)), (px - 0.2 + 0.1 * j, py + 0.2 - 0.04 * (j % 3)), color="#C9CDD3", width=2.6)
            words(c, (x + 0.4, 1.75), "8 May: no entry.", pos="right", colour="mutedtext")
        (hook if k else cross)(c, x + 3.2, 0.33, r=0.2)
