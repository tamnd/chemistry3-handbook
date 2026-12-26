"""B2, Chapter 12: one double bond and two guests."""

from _b2_12 import LABEL, LEAF, OXYGEN, WRONG, arrow, beads, co2, lines, o2, page, panel, words

from chb.figlib import FULL, figure

H = 2.5


@figure("b2-12-co2-or-o2", size=(FULL, H), aspect="auto", kind="drawing",
        alt="In the middle a chain of five beads with a double bond between the second and the third. With CO2, to the left, two chains of three beads come out, and one bead is filled. "
            "With O2, to the right, one chain of three and one of two come out.")
def guests(c):
    page(c, FULL, H)
    panel(c, 0.1, 0.1, 4.75, 6.2, LEAF, 0.96)
    panel(c, 8.7, 0.1, 13.35, 6.2, WRONG, 0.97)
    p = beads(c, 6.73 - 0.96, 3.3, 5, (), 0.48, 0.15)
    for s in (-0.05, 0.05):
        c.segment((p[1][0] + 0.15, 3.3 + s), (p[2][0] - 0.15, 3.3 + s), color="ink", width=1.2)
    lines(c, 6.73, 4.35, ["the five with its", "double bond"])
    arrow(c, (5.5, 3.3), (4.9, 3.3), LEAF, 2.0)
    arrow(c, (7.95, 3.3), (8.55, 3.3), WRONG, 2.0)
    co2(c, 2.4, 5.5)
    o2(c, 11.0, 5.5, (False, False))
    words(c, 3.35, 5.5, "CO₂", LEAF, "right")
    words(c, 11.75, 5.5, "O₂", OXYGEN, "right")
    for y, mark in ((4.05, (0,)), (3.2, ())):
        beads(c, 1.95, y, 3, mark, 0.48, 0.15)
    arrow(c, (2.43, 2.75), (2.43, 1.95), LEAF, 1.4)
    lines(c, 2.43, 1.3, ["both go into the round:", "one carbon won"], LEAF)
    beads(c, 10.55, 4.05, 3, (), 0.48, 0.15)
    beads(c, 10.55, 3.2, 2, (), 0.48, 0.15)
    words(c, 11.75, 3.2, "a two", WRONG, "right")
    arrow(c, (11.03, 2.75), (11.03, 1.95), WRONG, 1.4)
    lines(c, 11.03, 1.3, ["the two does not fit:", "ATP and carbon lost"], WRONG)
    words(c, 6.73, 1.0, "ring: from CO₂", LABEL)
