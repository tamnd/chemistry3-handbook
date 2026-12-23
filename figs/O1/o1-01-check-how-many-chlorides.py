"""O1, Chapter 1, fig:car-chlorides. The skeleton of 2-methylbutane, for a check question. It gives no numbers."""

from _o1_01 import STRUT, along, page, read, skeleton

from chb.figlib import FULL, figure

W = round(0.8 * FULL, 2)


@figure("o1-01-check-how-many-chlorides", size=(W, 1.0), aspect="auto", kind="drawing",
        alt="The skeleton of 2-methylbutane: a chain of four carbon atoms with one more carbon on the second. Beside it stands one chlorine atom, to be put in the place of one hydrogen.")
def chlorides(c):
    page(c, W, 1.0)
    mol = read("2-methylbutane")
    assert mol.formula == "C5H12"
    skeleton(c, along(mol), (3.9, 1.35), 0.85)
    c.text((7.2, 1.45), r"Cl", color="#15803D")
    c.text((7.2, 0.95), STRUT + "for one H", color="mutedtext")
