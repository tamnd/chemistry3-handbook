"""O2, Chapter 1, fig:mov-doors. The four moves at the atoms of methyl acetate."""

import numpy as np
from _o2 import MOVES, move, page
from _o2_01 import band, say
from _o2_lew import lew

from chb.figlib import FULL, figure

H = 2.6
B = 1.35
ATOMS = {"C": ("C", 0, 0), "O": ("O", 0, 1), "o": ("O", 0.866, -0.5), "m": ("", 1.63, -0.06), "a": ("C", -0.866, -0.5), "h": ("H", -1.366, 0.366), "i": ("H", -1.866, -0.5), "j": ("H", -0.866, -1.5)}
BONDS = [("C", "O", 2), ("C", "o", 1), ("o", "m", 1), ("C", "a", 1), ("a", "h", 1), ("a", "i", 1), ("a", "j", 1)]
WORDS = {"A": ("a pair comes to this carbon,", "and the π pair goes to O"), "L": ("this group goes", "and takes a pair with it"),
         "H": ("a base takes this H", "and leaves its pair"), "E": ("the pair that is left here", "attacks another C=O")}


@figure("o2-01-four-doors-of-one-molecule", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Methyl acetate with all atoms of the CH3 group at C=O. Four coloured squares stand round it, each with a line to its atom. A at the carbon atom of C=O: a pair comes to this carbon, and the pi pair goes to O. "
            "L at the OCH3 group: this group goes and takes a pair with it. H at an H atom beside C=O: a base takes this H and leaves its pair. E at the alpha carbon atom: the pair that is left here attacks another C=O.")
def doors(c):
    page(c, FULL, H)
    at = (6.6, 3.3)
    spot = {n: np.array(at) + B * np.array(v[1:]) for n, v in ATOMS.items()}
    band(c, [spot["C"]], "#0F6868", 0.33)
    band(c, [spot["a"]], "#86198F", 0.33)
    lew(c, ATOMS, BONDS, (), at, B)
    c.label(spot["m"] + (0.04, 0.12), "\\mathrm{CH_3}", pos="right", gap=0)
    for letter, atom, square, gap in (("A", "C", (9.0, 5.3), 0.36), ("L", "o", (9.0, 1.05), 0.3), ("H", "h", (4.25, 5.3), 0.3), ("E", "a", (4.25, 1.05), 0.36)):
        p, q = np.array(square), spot[atom]
        u = (q - p) / np.linalg.norm(q - p)
        c.arrow(p + 0.4 * u, q - gap * u, color=MOVES[letter], width=1.2)
        move(c, letter, *square, r=0.28)
        side, pos = (0.45, "right") if square[0] > 6 else (-0.45, "left")
        for j, words in enumerate(WORDS[letter]):
            say(c, square[0] + side, square[1] + 0.22 - 0.44 * j, words, MOVES[letter] if not j else "ink", pos)
