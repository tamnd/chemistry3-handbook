"""S15, Chapter 7, fig:run-one-last-spoon. Two quiet cups, and what a spoon of vinegar or of soda does in each."""

from _s15 import MARK, STRUT, WATER, open_cup, page, spoon

from chb.figlib import FULL, figure


def cup(c, x, y, fizz):
    open_cup(c, x, y, 2.9, 1.25, 0.45)
    if fizz:
        for k in range(7):
            c.circle((x - 1.0 + 0.33 * k, y + 0.66 + 0.1 * (k % 2)), 0.13 + 0.02 * (k % 3), n=18, width=0.6, fill="white")
        for u, v in ((-0.5, 1.15), (0.2, 1.35), (0.7, 1.1)):
            c.circle((x + u, y + v), 0.09, n=16, width=0.5, fill="white")


@figure("s15-07-one-last-spoon", size=(FULL, 2.75), kind="drawing",
        alt="A table with two columns, the quiet cup with 1 g of soda and the quiet cup with 5 g. A spoon of vinegar: the first cup stays quiet, the second fizzes. A spoon of soda: the first cup fizzes, the second stays quiet.")
def f(c):
    page(c, FULL, 2.75)
    c.text((6.2, 6.65), STRUT + "cup with 1 g of soda")
    c.text((10.9, 6.65), STRUT + "cup with 5 g of soda")
    for y, words, wet in ((3.75, "one spoon of vinegar", True), (0.55, "one spoon of soda", False)):
        c.segment((0.2, y + 2.65), (13.2, y + 2.65), color="light", width=0.8)
        spoon(c, 1.1, y + 1.35, 1.9, full=not wet)
        if wet:
            c.path([(0.72, y + 1.35), (1.48, y + 1.35)], color=WATER, width=2.0)
        c.text((1.75, y + 0.5), STRUT + words)
        for x, fizz in ((6.2, not wet), (10.9, wet)):
            cup(c, x, y + 0.55, fizz)
            c.text((x, y + 0.12), STRUT + ("it fizzes" if fizz else "it stays quiet"), color=MARK if fizz else "ink")
