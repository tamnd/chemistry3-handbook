"""O1, Chapter 10, fig:alk-error-sentence. 1-Phenylprop-1-ene and its two cations."""

import math

from _o1_10 import GREY, HIGH, LOW, bones, mid, mol, page, words

from chb.figlib import FULL, figure

H = 2.2
S = math.sin(math.radians(60))
RING = [(S, 0.5), (S, -0.5), (0, -1), (-S, -0.5), (-S, 0.5), (0, 1)]
PTS = [*RING, (2 * S, 1), (3 * S, 0.5), (4 * S, 1)]
BONDS = [(0, 1, 3), (1, 2), (2, 3, 3), (3, 4), (4, 5, 3), (5, 0), (0, 6), (6, 7), (7, 8)]


@figure("o1-10-error-sentence-without-reason", size=(FULL, H), kind="drawing",
        alt="Left: 1-phenylprop-1-ene, with the words: one hydrogen atom on each carbon atom. Right, above: the cation with the plus sign beside the ring of "
            "benzene, better. Right, below: the cation with the plus sign one place further away.")
def error(c):
    page(c, FULL, H)
    assert mol("1e-1-phenylprop-1-ene").counts == {"C": 9, "H": 10}
    mid(c, "1e-1-phenylprop-1-ene", 2.1, 3.1, bond=0.72)
    words(c, 2.1, 1.75, "one H on each carbon atom", GREY)
    words(c, 2.1, 1.33, "of the double bond", GREY)
    for y, plus, lines, colour, at in ((4.15, 6, ["better: the cloud", "of the ring helps"], LOW, (6.35, 3.55)),
                                       (1.4, 7, ["no help", "from the ring"], HIGH, (6.35, 2.15))):
        c.path([(4.55, 2.85), at], width=0.8, arrow="->")
        bones(c, 7.35, y - 0.05, PTS, BONDS, unit=0.66, plus=plus)
        for j, t in enumerate(lines):
            words(c, 11.95, y + 0.21 - 0.42 * j, t, colour)
