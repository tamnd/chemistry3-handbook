"""P4, Chapter 11, fig:hel-check-too-much. Four surfaces with sixteen places for a check question."""

from _p4_11 import FULL, neighbours, page, tray

from chb.figlib import figure

SURFACES = (["A...", ".AB.", "....", "B..A"], ["ABAB", "BABA", "ABAB", "BABA"], ["AAAA", "AABA", "AAAA", "AAAA"], ["AABB", "AABB", "BBAA", "BBAA"])
assert [len(neighbours(s)) for s in SURFACES] == [1, 24, 4, 8]


@figure("p4-11-check-too-much", size=(FULL, 1.55), kind="drawing",
        alt="Four surfaces with four rows of four places. The first is nearly empty, with three A and two B. The second is full, with A and B in turn "
            "like a chessboard. The third is full of A with one B. The fourth is full, with four blocks of four places, A and B in turn.")
def four(c):
    page(c, FULL, 1.55)
    for i, rows in enumerate(SURFACES):
        x = 0.25 + 3.4 * i
        tray(c, x, 2.95, rows, 0.68)
        c.text((x + 1.36, 3.4), f"surface {i + 1}", pos="center")
