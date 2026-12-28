"""T4, Chapter 11, fig:btx-summary-take-sort-join. The chapter on one page."""

from _t4_11 import COTTON, FULL, GREY, NITRO, OXY, PARA, POLY, ROUND, arrow, figure, page, unit, words

H = 3.1


@figure("t4-11-summary-take-sort-join", size=(FULL, H), kind="drawing",
        alt="Four boxes in a row: take, sort, join, use. Take gives benzene, toluene and xylenes. Below sort stands turn, with a loop back. After join come four results: bottle and shirt, phenol with propanone beside it, a dye with two halves, nylon. Below, a scale from tonnes with little waste to grams with much.")
def draw(c):
    page(c, FULL, H)
    y = 5.2
    unit(c, 1.5, y, ["take", "from the fire"], 2.4, 1.3, colour=PARA, strong=True)
    unit(c, 5.0, y, ["sort", "by shape"], 2.4, 1.3, colour=PARA, strong=True)
    unit(c, 5.0, 2.4, ["turn", "the rest"], 2.4, 1.3, colour=ROUND, strong=True)
    unit(c, 8.5, y, ["join", "with a partner"], 2.4, 1.3, colour=PARA, strong=True)
    for a, b in ((2.75, 3.75), (6.25, 7.25)):
        arrow(c, [(a, y), (b, y)], colour="ink")
    arrow(c, [(5.5, y - 0.7), (5.5, 3.1)], "round")
    arrow(c, [(4.5, 3.1), (4.5, y - 0.7)], "round")
    words(c, 1.5, 3.7, ["benzene", "toluene", "xylenes"], colour="mutedtext")
    for k, (t, ink) in enumerate((("bottle and shirt", POLY), ("phenol, and its pair", OXY), ("a dye of two halves", NITRO), ("nylon", COTTON))):
        v = 6.9 - 1.1 * k
        arrow(c, [(9.75, y), (10.15, v)] if abs(v - y) > 0.5 else [(9.75, y), (10.15, v)], colour=GREY)
        words(c, 10.3, v, t, pos="right", colour=ink, gap=0)
    c.path([(7.2, 1.7), (13.0, 1.7)], arrow="<->", width=1.1)
    words(c, 7.2, 2.15, "tonnes", pos="right", gap=0)
    words(c, 13.0, 2.15, "grams", pos="left", gap=0)
    words(c, 7.2, 1.2, "little waste per kg", pos="right", colour="mutedtext", gap=0)
    words(c, 13.0, 1.2, "much waste per kg", pos="left", colour="mutedtext", gap=0)
