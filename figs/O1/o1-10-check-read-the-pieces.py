"""O1, Chapter 10, fig:alk-check-pieces. Three cuts."""

from _o1_10 import GREY, box, mid, page, way, words

from chb.figlib import FULL, figure

H = 2.7
LINES = [("acetone", "formaldehyde"), ("ethanal", "ethanal"), ("hexanedial",)]


@figure("o1-10-check-read-the-pieces", size=(FULL, H), kind="drawing",
        alt="Three lines, each with an empty box, an arrow with the word ozone, and the pieces. First: propan-2-one and methanal. Second: ethanal and ethanal. Third: one single piece, a chain of six "
            "carbon atoms with a double bond to oxygen at each end.")
def check(c):
    page(c, FULL, H)
    for k, pieces in enumerate(LINES):
        y = 5.7 - 2.25 * k
        words(c, 0.5, y, str(k + 1), GREY)
        box(c, 2.6, y, 2.2, 1.35, "?")
        way(c, 4.4, y, 1.3)
        words(c, 5.05, y + 0.33, "ozone")
        for j, record in enumerate(pieces):
            mid(c, record, 9.3 if len(pieces) == 1 else 7.6 + 3.6 * j, y, bond=0.7)
        if len(pieces) == 2:
            words(c, 9.4, y, "+")
