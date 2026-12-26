"""B2, Chapter 12: one round as rows of beads."""

from _b2_12 import LABEL, LEAF, arrow, beads, lines, page, panel, words

from chb.figlib import FULL, figure

H = 2.8
S = 0.36


@figure("b2-12-answer-round", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three rows of five open beads with a filled bead beside each. Then six rows of three, and three of them have one filled bead. Then one row of three with a filled bead leaves, "
            "and three rows of five remain, with two filled beads in them.")
def round_(c):
    page(c, FULL, H)
    for y in (5.3, 3.8, 2.3):
        beads(c, 0.45, y, 5, (), S, 0.13)
        beads(c, 2.55, y, 1, (0,), S, 0.13)
        words(c, 2.22, y, "$+$")
        for d, mark in ((0.3, (0,)), (-0.3, ())):
            beads(c, 5.2, y + d, 3, mark, S, 0.13)
        arrow(c, (3.0, y), (4.7, y), "mutedtext", 1.2)
    lines(c, 1.5, 6.4, ["15 + 3"])
    words(c, 5.55, 6.4, "18")
    panel(c, 9.7, 4.75, 13.0, 5.95, LEAF, 0.85)
    beads(c, 10.0, 5.35, 3, (0,), S, 0.13)
    words(c, 11.2, 5.35, "leaves", LEAF, "right")
    arrow(c, (6.4, 5.4), (9.55, 5.4), LEAF, 1.6)
    for y, mark in ((3.6, (0,)), (2.8, (2,)), (2.0, ())):
        beads(c, 10.0, y, 5, mark, S, 0.13)
    arrow(c, (6.4, 2.8), (9.55, 2.8), "mutedtext", 1.6)
    words(c, 11.35, 6.4, "3 + 15")
    words(c, 3.85, 1.35, "breaks at once", "mutedtext")
    lines(c, 8.0, 4.35, ["6 ATP", "6 NADPH"])
    words(c, 8.0, 2.35, "3 ATP")
    words(c, 6.73, 0.45, "ring: came in with the three CO₂", LABEL)
