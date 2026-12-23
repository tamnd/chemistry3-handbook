"""A2, Chapter 10, fig:crs-opening. Four cards of linalool on a board, and no thread between them."""

from _a2_10 import CARDS, FULL, GREY, INFRARED, MASS, STRUT, WIDE, WRONG, board, figure, page, piece, pin, tint


@figure("a2-10-opening-board", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="A board of cork with four cards. CH2=CH has one free end, C with CH3 and OH has two, CH2-CH2 has two, and CH=C with two "
            "CH3 has one. No thread joins them. A slip in the middle says: C10H18O, 154 u, two double bonds, who stands beside whom?")
def opening(c):
    page(c, FULL, 2.9)
    board(c, 0.05, 0.05, WIDE - 0.05, 7.3)
    for (words, under, ends), (x, y, w) in zip(CARDS, ((2.4, 5.75, 3.0), (10.6, 1.65, 3.7), (2.9, 1.65, 3.3), (10.4, 5.75, 4.1)), strict=True):
        piece(c, x, y, w, 1.75, words, under, ends)
        pin(c, x, y + 0.72)
    c.rounded_rect(4.55, 2.9, 8.35, 4.5, 0.06, color=GREY, width=0.9, fill=tint("#FDE68A", 0.55))
    pin(c, 6.45, 4.37)
    c.text((6.45, 4.0), STRUT + r"C$_{10}$H$_{18}$O, 154 u, $D$ = 2")
    c.text((6.45, 3.32), STRUT + "who stands beside whom?", color=WRONG)
