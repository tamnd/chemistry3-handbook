"""S15, Chapter 5, fig:pct-one-slip-three-molecules. Formaldehyde, acetic acid and glucose have the same slip."""

from _s15 import MARK, page
from _s15_05 import slip_of

from chb.figlib import FULL, figure, models, molecules
from chb.figlib import chem as ch

ROWS = ((1.7, "formaldehyde", "CH2O", 1, 0, 0, "formaldehyde"), (5.5, "acetic-acid", "C2H4O2", 2, 0, 0, "acetic acid"), (10.6, "beta-d-glucose", "C6H12O6", 6, 20, 35, "glucose"))


@figure("s15-05-one-slip-three-molecules", size=(FULL, 2.35), kind="molecule-3d",
        alt="Three molecules as balls and sticks: formaldehyde CH2O, acetic acid C2H4O2 and glucose C6H12O6. A bracket under all three says: one slip, C 40.0, H 6.7, O 53.3 percent.")
def f(c):
    page(c, FULL, 2.35)
    parts = []
    for x, name, formula, n, turn, tilt, word in ROWS:
        atoms = dict(ch.atoms_of(formula))
        assert atoms == {"C": n, "H": 2 * n, "O": n}
        assert slip_of(atoms) == [("C", "40.0"), ("H", "6.7"), ("O", "53.3")]
        mol = molecules.structure(f"structures/{name}.yaml")
        if n < 6:
            parts += models.pieces(c, mol, turn, tilt, 0.58, (x, 3.95))
        else:
            models.molecule(c, mol, turn=turn, tilt=tilt, scale=0.58, at=(x, 3.95), more=parts)
        c.text((x, 1.75), r"\strut " + word)
        c.label((x, 1.3), ch.tex(formula), pos="center")
    c.path([(0.4, 1.0), (0.4, 0.8), (12.9, 0.8), (12.9, 1.0)], color=MARK, width=1.0)
    c.text((6.67, 0.4), r"one slip for all three: C 40.0\,\%, H 6.7\,\%, O 53.3\,\%", color=MARK)
