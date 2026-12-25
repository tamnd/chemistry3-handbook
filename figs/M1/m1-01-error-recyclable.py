"""M1, Chapter 1, fig:btl-error-recyclable. A 5 read as a promise, struck out, and read as a name."""

from _m1_01 import RIGHT, WRONG, cross, hook, lines, page, panel, triangle, words

from chb.figlib import FULL, figure

W = FULL * 0.95


@figure("m1-01-error-recyclable", size=(W, 1.4), kind="drawing",
        alt="The same triangle with a 5 twice. Left the words: they will make something new from me, struck out in red. Right the words: I am polypropylene, with a green hook.")
def error(c):
    page(c, W, 1.4)
    for x, colour, head, t, mark in ((3.2, WRONG, "a promise?", ("They will make", "something new from me."), cross), (9.58, RIGHT, "a name", ("I am polypropylene.",), hook)):
        panel(c, x - 3.05, 0.2, x + 3.05, 3.35, colour=colour, k=0.97)
        words(c, x, 2.9, head, colour)
        triangle(c, x - 1.95, 1.35, 0.8, "5")
        lines(c, x + 0.8, 1.5, t)
        mark(c, x + 2.6, 2.9)
