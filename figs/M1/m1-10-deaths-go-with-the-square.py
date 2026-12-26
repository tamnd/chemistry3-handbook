"""M1, Chapter 10: deaths go with the square."""

from _m1_10 import ONE, RADICAL, dot, graph, page, words

from chb.figlib import FULL, figure


H = 2.6


@figure("m1-10-deaths-go-with-the-square", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two straight lines on scales in steps of ten that meet at 1 and 1. The growth falls to a tenth when the level of the radicals falls to a tenth. The deaths fall to a hundredth.")
def squares(c):
    page(c, FULL, H)
    f = graph(c, (-2, 0), (-4, 0), (1.9, 1.2, 9.0, 5.75), (-2, -1, 0), (-4, -3, -2, -1, 0), "level of the radicals", "rate, 1 in an ordinary flask", xl=("0.01", "0.1", "1"),
              yl=("0.0001", "0.001", "0.01", "0.1", "1"))
    f.curve(lambda x: x, -2, 0, color=ONE, width=1.9, n=2)
    f.curve(lambda x: 2 * x, -2, 0, color=RADICAL, width=1.9, dash="dashed", n=2)
    for y, colour, a, b in ((-1, ONE, "growth", "a tenth is left"), (-2, RADICAL, "deaths", "a hundredth is left")):
        p = f(-1, y)
        dot(c, p, "circle" if y == -1 else "square", colour)
        words(c, 9.5, p[1] + 0.21, a, colour, "right")
        words(c, 9.5, p[1] - 0.21, b, "mutedtext", "right")
        c.segment((9.4, p[1]), (p[0] + 0.15, p[1]), color=colour, width=0.6)
