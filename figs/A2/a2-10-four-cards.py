"""A2, Chapter 10, fig:crs-four-cards. The four cards of linalool with six free ends. The moving twin is interactive/string-board."""

from _a2_10 import CARDS, FULL, STRUT, WIDE, WRONG, board, figure, page, piece


@figure("a2-10-four-cards", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Four cards in a row on the board. CH2=CH has one ring, at its right edge. C with CH3 and OH has a ring at the left and one at the right. "
            "CH2-CH2 has a ring at both sides too. CH=C with two CH3 has one ring, at its left edge. Below stands: 1 + 2 + 2 + 1 = 6 free ends, so "
            "three joints.")
def cards(c):
    page(c, FULL, 1.75)
    board(c, 0.05, 0.05, WIDE - 0.05, 4.4)
    for (words, under, ends), (x, w) in zip(CARDS, ((1.6, 2.4), (4.85, 2.9), (8.15, 2.6), (11.55, 3.2)), strict=True):
        piece(c, x, 2.65, w, 1.7, words, under, ends)
        c.text((x, 1.4), STRUT + (f"{len(ends)} free end" + "s" * (len(ends) - 1)), color=WRONG)
    c.text((6.73, 0.6), STRUT + "6 free ends, so 3 joints")
