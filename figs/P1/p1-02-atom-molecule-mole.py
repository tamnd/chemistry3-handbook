"""P1, Chapter 2, fig:mol-atom-molecule-mole. A mole of what? Six units each of O, O2 and NaCl."""

from _p1_02 import ATOM

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

UNITS = (("O", "O atoms", ATOM["O"]), ("O2", "$\\mathrm{O_2}$ molecules", 2 * ATOM["O"]),
         ("NaCl", "NaCl pairs", ATOM["Na"] + ATOM["Cl"]))


@figure("p1-02-atom-molecule-mole", size=(FULL, 2.35), kind="particles",
        alt="Three boxes with six units each. The first has 6 single oxygen atoms, and one mole of them has 16.00 g. The "
            "second has 6 pairs of oxygen atoms, which are oxygen molecules, 32.00 g for a mole. The third has a block "
            "of 6 sodium ions and 6 chloride ions, 58.44 g for a mole of pairs.")
def atom_molecule(c):
    for k, (species, words, mass) in enumerate(UNITS):
        x = 6.6 * k
        vessel = ch.box(c, x, 0, x + 5.6, 4.6)
        if species == "NaCl":
            for i in range(4):
                for j in range(3):
                    ion = ("Na", 0.36, 1) if (i + j) % 2 else ("Cl", 0.56, -1)
                    ch.atom(c, (x + 1.35 + 0.96 * i, 1.34 + 0.96 * j), ion[0], r=ion[1], show="mark")
        else:
            ch.fill(c, vessel, {species: 6}, r=0.5, seed=5)
        c.text((x + 2.8, 5.2), f"6 {words}")
        c.text((x + 2.8, -0.65), f"one mole: {mass:.2f} g")
