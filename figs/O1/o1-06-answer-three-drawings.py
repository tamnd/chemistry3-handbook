"""O1, Chapter 6, fig:mir-answer-three. (R)-2-Bromobutane with wedges, in the circle of Newman and in the cross of Fischer."""

import numpy as np
from _o1_06 import grey, mid, page, words

from chb.figlib import FULL, figure, molecules

RANK = ("Br", "CH2CH3", "CH3", "H")
CROSS = {"CH3": (0, 1, -1), "CH2CH3": (0, -1, -1), "Br": (-1, 0, 1), "H": (1, 0, 1)}      # level lines come toward the reader


def letter(place):
    a, b, d, _ = (np.array(place[g], float) for g in RANK)
    return "R" if np.dot(np.cross(a, b), d) * -1 > 0 else "S"


assert letter(CROSS) == "R"
assert letter({"Br": (0, 1, 0), "CH2CH3": (0.87, -0.5, 0.1), "CH3": (-0.87, -0.5, 0.1), "H": (0, 0, -1)}) == "R"     # with the clock, H behind


@figure("o1-06-answer-three-drawings", size=(FULL, 1.95), aspect="auto", kind="structure",
        alt="(R)-2-bromobutane three times. As a zigzag with bromine on a wedge. As a Newman circle with CH3, Br and H in front, and CH3 behind opposite the front "
            "CH3. As a cross with CH3 above, CH2CH3 below, Br at the left and H at the right.")
def three(c):
    page(c, FULL, 1.95)
    mol = molecules.structure("structures/2-bromobutane-r.yaml")
    mid(c, mol, 2.2, 2.9, 0.85)
    c.fixed = 0
    words(c, 2.2, 0.95, "with wedges")
    molecules.newman(c, mol, (2, 4), (1, 5), 180, at=(6.73, 2.9), r=0.55)
    c.fixed = 0
    words(c, 6.73, 0.95, "the circle of Newman")
    grey(c, 6.73, 0.45, "front carbon 2, rear carbon 3")
    x, y = 11.2, 2.9
    c.segment((x - 0.75, y), (x + 0.75, y), color="ink", width=1.3)
    c.segment((x, y - 0.75), (x, y + 0.75), color="ink", width=1.3)
    names = {"CH3": r"$\mathrm{CH_3}$", "CH2CH3": r"$\mathrm{CH_2CH_3}$", "Br": "Br", "H": "H"}
    for g, (u, v, _) in CROSS.items():
        words(c, x + 1.0 * u, y + 1.02 * v, names[g])
    words(c, x, 0.95, "the cross of Fischer")
