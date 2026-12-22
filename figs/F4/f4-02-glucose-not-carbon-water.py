"""F4, Chapter 2, fig:sym-carbohydrate. The count of glucose fits six carbons and six waters, and the molecule has no water in it."""

from _f4_signs import COUNT, MARK, STRUT, page
from _f4_skel import centred

from chb.figlib import FULL, figure, molecules
from chb.figlib import chem as ch

COLOURS = "real"
MOL = molecules.structure("structures/beta-d-glucose.yaml")
assert ch.atoms_of(MOL.formula) == ch.atoms_of("C6(H2O)6") == {"C": 6, "H": 12, "O": 6}


@figure("f4-02-glucose-not-carbon-water", size=(FULL, 2.6), aspect="auto", kind="structure",
        alt="Left: six carbon atoms and six molecules of water, 24 atoms in all, with the formula C6(H2O)6. Right: a molecule of glucose, "
            "C6H12O6, with a letter for each atom: the same 24 atoms, but each oxygen in it has one hydrogen or none.")
def glucose_not_carbon_water(c):
    page(c, FULL, 2.6)
    for k in range(6):
        x, y = 1.0 + 1.45 * (k % 3), 4.75 - 1.95 * (k // 3)
        ch.molecule(c, (x, y), "C", r=0.33, show="symbol")
        ch.molecule(c, (x, y - 0.95), "H2O", r=0.33)
    centred(c, (9.6, 3.35), lambda cc, at: molecules.skeletal(cc, MOL, at, 1.0, letters="all"))
    c.label((2.45, 0.85), r"\mathrm{C_6(H_2O)_6}", pos="center")
    c.text((2.45, 0.35), STRUT + "the count fits", color=COUNT)
    c.label((9.6, 0.85), ch.tex(MOL.formula), pos="center")
    c.text((9.6, 0.35), STRUT + "and no water is in it", color=MARK)
