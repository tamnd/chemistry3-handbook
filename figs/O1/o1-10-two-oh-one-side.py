"""O1, Chapter 10, fig:alk-two-oh. Cyclohexene with permanganate and with bromine."""

from _o1_10 import GREY, HIGH, LOW, mid, page, words

from chb.figlib import FULL, figure

H = 2.6


@figure("o1-10-two-oh-one-side", size=(FULL, H), kind="structure",
        alt="Cyclohexene at the left. The upper arrow, permanganate, leads to cis-cyclohexane-1,2-diol with both OH groups on the same sort of wedge. The lower arrow, bromine, leads to "
            "trans-1,2-dibromocyclohexane with one bromine atom on a wedge and one on dashes.")
def two(c):
    page(c, FULL, H)
    mid(c, "cyclohexene", 1.3, 3.3, bond=0.7)
    for y, colour, what, record, lines in ((4.9, LOW, "permanganate", "cyclohexane-1-2-diol-cis", ["one partner,", "one side"]),
                                           (1.6, HIGH, "bromine", "1-2-dibromocyclohexane-1r2r", ["a bridge,", "two sides"])):
        c.path([(2.6, 3.3 + (0.35 if y > 3 else -0.35)), (3.9, y), (6.6, y)], color=colour, width=1.0, arrow="->")
        words(c, 5.2, y + 0.33, what, colour)
        mid(c, record, 8.6, y, bond=0.7)
        for k, t in enumerate(lines):
            words(c, 11.9, y + 0.21 - 0.42 * k, t, GREY)
