"""P1, Chapter 2, fig:mol-same-empirical-formula. Three molecules with the ratio of atoms 1 : 2 : 1."""

from _p1_02 import ATOM
from chb.figlib import FULL, figure, models, molecules
from chb.figlib import chem as ch

UNIT = ATOM["C"] + 2 * ATOM["H"] + ATOM["O"]
ROWS = (("formaldehyde", "CH2O", 1, 0, 0), ("acetic-acid", "C2H4O2", 2, 0, 0), ("beta-d-glucose", "C6H12O6", 6, 20, 35))


@figure("p1-02-same-empirical-formula", size=(FULL, 2.6), kind="molecule-3d",
        alt="Three molecules as balls and sticks. Formaldehyde, CH2O, one unit, 30.03 g/mol. Acetic acid, C2H4O2, two "
            "units, 60.05 g/mol. Glucose, C6H12O6, six units, 180.16 g/mol.")
def same_formula(c):
    for x, (name, formula, n, turn, tilt) in zip((0, 4.0, 9.4), ROWS):
        assert dict(ch.atoms_of(formula)) == {"C": n, "H": 2 * n, "O": n}
        models.molecule(c, molecules.structure(f"structures/{name}.yaml"), turn=turn, tilt=tilt, scale=0.72, at=(x, 0))
        c.text((x, -2.6), {"formaldehyde": name, "acetic-acid": "acetic acid"}.get(name, "glucose"))
        c.label((x, -3.1), ch.tex(formula), pos="center")
        c.label((x, -3.6), f"{n * UNIT:.2f}\\ \\mathrm{{g/mol}}", pos="center")
