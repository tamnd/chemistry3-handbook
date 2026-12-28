"""T4, Chapter 2, fig:fed-error-own-source. The wrong picture with a source for each thing, and the tree."""

from _t4_02 import BACK, FULL, RIGHT, WRONG, arrow, box, cross, figure, hook, page, unit


@figure("t4-02-error-own-source", size=(FULL, 2.7), kind="drawing",
        alt="On the left, with a red cross, four things with four boxes, one for each. On the right, with a green hook, the same four things hang on one trunk of ethene that comes from oil or gas.")
def views(c):
    page(c, FULL, 2.7)
    names = ("bag", "pipe", "shirt", "cup")
    for x0, mark in ((0.2, cross), (7.0, hook)):
        box(c, x0, 0.3, x0 + 6.4, 6.4)
        mark(c, x0 + 6.0, 5.95)
    for i, n in enumerate(names):
        x = 1.15 + 1.5 * i
        unit(c, x, 4.6, n, w=1.2, h=0.8)
        unit(c, x, 1.7, ["its own", "source"], w=1.35, h=1.1, colour=WRONG)
        arrow(c, [(x, 2.3), (x, 4.15)], colour=WRONG)
        x += 6.8
        unit(c, x, 4.6, n, w=1.2, h=0.8)
        c.path([(10.2, 2.65), (10.2, 3.1), (x, 3.6), (x, 4.2)], color=RIGHT, width=2.2, layer=BACK)
    unit(c, 10.2, 2.25, "ethene", w=2.2, h=0.8, colour=RIGHT, strong=True)
    unit(c, 10.2, 0.95, "oil or gas", w=2.2, h=0.7)
    c.segment((10.2, 1.3), (10.2, 1.85), color=RIGHT, width=2.2)
