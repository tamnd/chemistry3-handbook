"""A2, Chapter 13, fig:wrg-pieces. The board with the pieces of both suspects; only the cards at the bottom differ."""

from _a2_13 import A, B, FULL, GREY, STRUT, board, card, figure, page, thread


@figure("a2-13-same-pieces-other-joints", size=(FULL, 2.8), aspect="auto", kind="story",
        alt="A board with two columns of cards, 2002 on the left and today on the right. Threads join equal cards: 5 CH3, 12 CH and "
            "6 C; 2 C=C and 2 C=O; 6 rings; OH and OCH3; one epoxide. The cards at the bottom have no thread: a peroxide bridge "
            "O-O on the left, a second epoxide and an ether on the right.")
def same_pieces_other_joints(c):
    page(c, FULL, 2.8)
    board(c, 0.05, 0.05, 13.4, 7.05)
    c.text((3.4, 6.65), STRUT + "structure of 2002", color=B)
    c.text((10.05, 6.65), STRUT + "structure of today", color=A)
    for k, words in enumerate((r"5 CH$_3$, 12 CH, 6 C", "2 C=C and 2 C=O", "6 rings", r"OH and OCH$_3$", "1 epoxide")):
        y = 5.95 - 0.87 * k
        a = card(c, 3.4, y, 4.6, 0.68, words, line=0.4)
        b = card(c, 10.05, y, 4.6, 0.68, words, line=0.4)
        thread(c, a, b, colour=GREY, ends=((5.7, y), (7.75, y)), sag=0.06)
    card(c, 3.4, 0.95, 4.6, 1.15, ["a bridge of two", "oxygen atoms, C-O-O-C"], line=0.45, colour=B, strong=True)
    card(c, 10.05, 0.95, 4.6, 1.15, ["1 more epoxide", "and 1 ether, C-O-C"], line=0.45, colour=A, strong=True)
