"""T6, Chapter 7, section 5. A corner that takes no part: the tracer comes out too early, and a thin tail comes late."""

from _t6 import TANK, WRONG, curve, page, plot, rect, says, soft, tint, words
from _t6_07 import BACK, FILL, FULL, faulty, figure, same, tanks_e

H = 2.7
same(faulty(1, 0, 0.25), 0.736, 3)


@figure("t6-07-dead-corner", size=(FULL, H), kind="apparatus",
        alt="Left: a vessel with a stream that turns through the upper part. The lower corners are grey and have the words: dead corner. Right: two curves E of t. The dashed one is the whole tank with the mean at one. The full one starts higher and falls faster; its mean stands at 0.75.")
def way(c):
    page(c, FULL, H)
    x0, x1, y0 = 1.3, 5.1, 1.2
    rect(c, x0, y0, x1, 4.9, colour=None, width=0, fill=tint(TANK, 0.86), layer=BACK)
    for s, x in ((1, x0), (-1, x1)):
        c.path([(x, y0), (x, 3.15), *soft([(x, 3.15), (x + s * 0.35, 2.0), (x + s * 1.75, y0)]), (x, y0)], closed=True, color=None, width=0, fill=tint("#5F6B7A", 0.45), layer=FILL)
    c.path([(x0, 5.4), (x0, 4.75)], color=TANK, width=2.4)
    c.path([(x0, 4.35), (x0, y0), (x1, y0), (x1, 4.35)], color=TANK, width=2.4)
    c.path([(x1, 5.4), (x1, 4.75)], color=TANK, width=2.4)
    for a, b in ((x0 - 1.0, x0), (x1, x1 + 1.0)):
        for y in (4.35, 4.75):
            c.segment((a, y), (b, y), color=TANK, width=1.4)
    c.path(soft([(x0 - 0.9, 4.55), (2.4, 4.6), (4.6, 4.2), (4.3, 2.6), (3.2, 2.1), (2.1, 2.7), (2.3, 3.9), (3.9, 3.9), (x1 + 0.95, 4.55)]), color="ink", width=1.4, arrow="->")
    words(c, 3.2, 0.75, "dead corners", colour=WRONG)
    c.segment((2.2, 0.9), (1.7, 1.6), color=WRONG, width=0.9)
    c.segment((4.2, 0.9), (4.7, 1.6), color=WRONG, width=0.9)
    at = plot(c, (7.6, 1.75, 12.6, 5.6), (0, 3), (0, 1.5), (1, 2, 3), (), r"time in units of $\tau$", "$E(t)$")
    curve(c, at, lambda x: tanks_e(1, x / 0.75) / 0.75, 0, 3, colour=WRONG, width=2.4)
    curve(c, at, lambda x: tanks_e(1, x), 0, 3, colour=TANK, width=1.6, dash="dashed")
    for m, col, t, h in ((0.75, WRONG, "mean 0.75", 1.15), (1, TANK, "mean 1", 0.75)):
        c.segment(at(m, 0), at(m, h), color=col, width=1.0, dash="dashed")
        words(c, *at(m + 0.04, h - 0.03), t, pos="right", colour=col)
    says(c, 13.3, 0.3, "model, one quarter of the volume is dead")
