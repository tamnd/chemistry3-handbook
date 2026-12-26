"""P6, Chapter 7, fig:keq-which. Three pairs of ladders to judge."""

from _p6_07 import FULL, GREY, MANY, SMALL, WAY, arrow, page, rungs, words

from chb.figlib import figure

PAIRS = ((0, 0.95, 1.1, 0.3), (0.9, 0.95, 0, 0.3), (0.9, 0.3, 0, 0.95))             # floor and step of X, floor and step of Y


@figure("p6-07-check-which-is-favoured", size=(FULL, 2.45), kind="energy-profile",
        alt="Three pairs of ladders, X on the left and Y on the right. First: Y starts higher and has narrow steps, X wide ones. Second: Y starts "
            "lower and has narrow steps, X wide ones. Third: Y starts lower and has wide steps, X narrow ones.")
def f(c):
    page(c, FULL, 2.45)
    for i, (ex, dx, ey, dy) in enumerate(PAIRS):
        x0 = 0.9 + 4.35 * i
        arrow(c, (x0 - 0.35, 1.0), (x0 - 0.35, 5.35), color=GREY, width=0.8)
        for x, e, d, color, s in ((x0, ex, dx, WAY, "X"), (x0 + 1.75, ey, dy, MANY, "Y")):
            rungs(c, x, x + 1.45, 1.2 + e, d, range(int((4.0 - e) / d) + 1), color=color, width=1.8)
            words(c, x + 0.72, 0.65, s, color=color)
        words(c, x0 + 1.6, 5.75, f"({i + 1})")
        if i < 2:
            c.segment((x0 + 3.6, 0.4), (x0 + 3.6, 5.9), color=GREY, width=0.5)
    words(c, 0.7, 5.6, "energy", pos="center", size=SMALL, color=GREY)
