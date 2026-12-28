"""E3, Chapter 9, fig:nos-allicin. Two alliin and water give allicin, two pyruvate ions and two ammonium ions."""

from _e3_09 import (
    FULL,
    GREY,
    PROTEIN,
    SMELL,
    SUGAR,
    WATER,
    H,
    atom,
    draw,
    figure,
    page,
    words,
)

# The chain of alliin from the allyl end to the carboxylate, with the bonds up and down by 30 degrees.
ALLIIN = {k + 1: (k * H, 0.5 * (k % 2)) for k in range(7)}
ALLIIN |= {8: (3 * H, 1.5), 9: (5 * H, 1.5), 10: (7 * H, 0.5), 11: (6 * H, -1.0)}
ALLICIN = {k + 1: (k * H, 0.5 * (k % 2)) for k in range(8)} | {9: (4 * H, -1.0)}
PYRUVATE = {1: (0, 0), 2: (H, 0.5), 3: (H, 1.5), 4: (2 * H, 0), 5: (3 * H, 0.5), 6: (2 * H, -1.0)}


@figure("e3-09-alliin-to-allicin", size=(FULL, 2.75), aspect="auto", kind="mechanism",
        alt="Above, two molecules of alliin, with a plus at the nitrogen and a minus at the carboxylate, and one of water. An arrow with the "
            "word alliinase goes down. Below, allicin with two sulfur atoms in a row, two pyruvate ions and two ammonium ions.")
def net(c):
    page(c, FULL, 2.75)
    b = 0.72
    words(c, 1.2, 5.6, "2", color="ink")
    draw(c, "[CH2:1]=[CH:2][CH2:3][S:4](=[O:8])[CH2:5][CH:6]([NH3+:9])[C:7](=[O:11])[O-:10]", ALLIIN, 1.75, 5.3, bond=b)
    words(c, 4.1, 4.15, "alliin: stays in the water", color=SUGAR)
    words(c, 8.1, 5.6, "+")
    atom(c, 9.3, 5.6, r"H_2O", WATER)
    c.path([(10.6, 5.6), (11.9, 5.6), (11.9, 3.7)], color=GREY, width=1.8, arrow="->")
    words(c, 11.75, 4.7, "alliinase", "left", PROTEIN)
    draw(c, "[CH2:1]=[CH:2][CH2:3][S:4][S:5](=[O:9])[CH2:6][CH:7]=[CH2:8]", ALLICIN, 0.45, 2.1, bond=b)
    words(c, 2.65, 0.45, "allicin: can fly", color=SMELL)
    words(c, 5.65, 2.25, "+")
    words(c, 6.35, 2.25, "2")
    draw(c, "[CH3:1][C:2](=[O:3])[C:4](=[O:6])[O-:5]", PYRUVATE, 6.95, 2.1, bond=b)
    words(c, 7.9, 0.45, "pyruvate", color="mutedtext")
    words(c, 10.05, 2.25, "+")
    atom(c, 11.45, 2.25, r"2\;NH_4^+")
    words(c, 11.45, 0.45, "ammonium", color="mutedtext")
