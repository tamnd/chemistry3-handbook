"""P2, Chapter 8, fig:pro-dye-two-forms. The coloured part of the cabbage dye, with one proton and without it."""

from chb.figlib import FULL, figure, molecules
from chb.figlib import chem as ch

COLOURS = "real"   # dark mode of the site keeps them


@figure("p2-08-dye-two-forms", size=(FULL, 2.3), kind="structure",
        alt="Two skeletal formulas of cyanidin, three rings each, with an equilibrium arrow between them. The left one has a "
            "positive charge on the oxygen atom of the middle ring and an OH group at the lower left. The right one has "
            "lost the proton of this group: it has C=O there, other double bonds in two of the rings, and no charge.")
def dye_two_forms(c):
    c.fixed = 1.0
    a, b = (molecules.structure(f"structures/{n}.yaml") for n in ("cyanidin", "cyanidin-base"))
    for mol, x, lit, name in ((a, 0, (19,), "acid form: red"), (b, 7.6, (14,), "base form: purple")):
        d = molecules._place(c, x, 0, lambda cc, p, mol=mol, lit=lit:
                             molecules.skeletal(cc, mol, at=p, bond=0.66, highlight=lit))
        c.text(((d.box[0] + d.box[2]) / 2, -2.0), name, color="muted")
    molecules.reaction_arrow(c, (5.95, 0.35), "<=>", 0.8)
    c.label((6.35, 0.47), "-\\," + ch.tex("H+"), pos="above", gap=5, color="accent")
