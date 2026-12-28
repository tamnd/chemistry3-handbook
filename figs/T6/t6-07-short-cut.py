"""T6, Chapter 7, section 5. A short cut from the inlet to the outlet, and its sign in the curve."""

from _t6 import GREY, TANK, WRONG, curve, page, plot, rect, says, soft, tint, under, words
from _t6_07 import FULL, figure, same, tanks_e

H = 2.7
same(2 / 10, 0.2, 9)


@figure("t6-07-short-cut", size=(FULL, H), kind="apparatus",
        alt="Left: a vessel with the inlet and the outlet both close to the top. A thick red stream runs straight from one to the other, and a thin one goes down and round. Right: the curve E of t. A high thin needle stands at the start with the words: the short cut. After it comes the slow fall of a tank.")
def way(c):
    page(c, FULL, H)
    x0, x1, y0, y1 = 1.3, 5.1, 1.2, 4.9
    rect(c, x0, y0, x1, y1, colour=None, width=0, fill=tint(TANK, 0.86))
    c.path([(x0, 5.4), (x0, 4.75)], color=TANK, width=2.4)
    c.path([(x0, 4.35), (x0, y0), (x1, y0), (x1, 4.35)], color=TANK, width=2.4)
    c.path([(x1, 5.4), (x1, 4.75)], color=TANK, width=2.4)
    for a, b in ((x0 - 1.0, x0), (x1, x1 + 1.0)):
        for y in (4.35, 4.75):
            c.segment((a, y), (b, y), color=TANK, width=1.4)
    c.arrow((x0 - 0.9, 4.55), (x1 + 0.95, 4.55), color=WRONG, width=3.2)
    c.path(soft([(x0 + 0.1, 4.45), (x0 + 0.7, 2.0), (3.2, 1.5), (x1 - 0.7, 2.0), (x1 - 0.1, 4.3)]), color=TANK, width=1.3, arrow="->")
    words(c, 3.2, 5.0, "the short cut", colour=WRONG)
    words(c, 3.2, 2.7, "the long way")
    at = plot(c, (7.6, 1.75, 12.6, 5.6), (0, 3), (0, 1.5), (1, 2, 3), (), r"time in units of $\tau$", "$E(t)$")
    f = lambda x: 0.64 * tanks_e(1, 0.8 * x)  # noqa: E731
    under(c, at, f, 0, 3, TANK)
    curve(c, at, f, 0, 3, colour=TANK, width=2.2)
    c.path([at(0.03, 0), at(0.03, 1.4)], color=WRONG, width=3.4)
    words(c, *at(0.14, 1.25), ["20 of 100 are out", "at once"], pos="right", colour=WRONG)
    words(c, *at(1.2, 0.5), "the other 80 wait longer", pos="right", colour=GREY)
    says(c, 13.3, 0.3, "model, the needle has no true height")
