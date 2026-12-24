"""P6, Chapter 2, fig:bol-one-trade. Three draws: a square moves, the giver is empty, one number twice."""

from _p6_02 import ENERGY, FULL, GREY, SMALL, arrow, named, page, pile, rect, words

from chb.figlib import figure


@figure("p6-02-one-trade", size=(FULL, 2.75), kind="drawing",
        alt="Three rows. In the first row the slips 5 and 2 are drawn, and player 5 with three squares gives one "
            "to player 2 with one square. In the second row player 8 has no square, so nothing moves. In the third "
            "row the slip 6 comes twice, and nothing moves.")
def f(c):
    page(c, FULL, 2.75)
    words(c, 1.75, 6.55, "the two slips", color=GREY)
    words(c, 5.3, 6.55, "before", color=GREY)
    words(c, 9.0, 6.55, "after", color=GREY)
    rows = ((5.0, 5, 2, 3, 1, "one square moves"), (3.0, 8, 1, 0, 2, "nothing moves"), (1.0, 6, 6, 2, None, "nothing moves"))
    for y, a, b, na, nb, s in rows:
        for x, d, t in ((0.8, a, "gives"), (2.3, b, "takes")):
            rect(c, x - 0.32, y - 0.1, x + 0.32, y + 0.6, fill="#6B7280", k=0.9)
            words(c, x, y + 0.25, str(d))
            words(c, x, y - 0.42, t, size=SMALL)
        moves = a != b and na > 0
        for x0, da, db in ((4.4, na, nb), (8.1, na - moves, nb + moves if nb is not None else None)):
            named(c, x0, y, str(a), r=0.26)
            pile(c, x0, y + 0.36, da)
            if db is not None:
                named(c, x0 + 1.8, y, str(b), r=0.26)
                pile(c, x0 + 1.8, y + 0.36, db)
        arrow(c, (6.75, y + 0.25), (7.5, y + 0.25))
        words(c, 10.65, y + 0.25, s, pos="right", color=ENERGY if moves else GREY)
