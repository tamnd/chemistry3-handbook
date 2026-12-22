"""F4, Chapter 13, fig:wor-stem-drawing. Atenolol and propranolol, with the nine atoms that they share."""

from _f4_skel import skeleton
from _f4_world import MARK, STRUT, page

from chb.figlib import FULL, figure, molecules

SHARED = range(1, 10)              # CC(C)NCC(O)CO at the start of both SMILES


@figure("f4-13-stem-in-the-drawing", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="The skeletal formulas of atenolol and propranolol. In colour is the part that both have: an oxygen atom, a carbon atom, a "
            "carbon atom with OH, another carbon atom, NH and a carbon atom with two methyl groups. The rings at the right ends differ.")
def stem_in_the_drawing(c):
    page(c, FULL, 1.75)
    a, p = (molecules.structure(f"structures/{n}.yaml") for n in ("atenolol", "propranolol"))
    assert a.smiles.startswith("CC(C)NCC(O)COc1") and p.smiles.startswith("CC(C)NCC(O)COc1")
    for mol, x, name in ((a, 3.55, "aten"), (p, 10.5, "propran")):
        skeleton(c, mol, (x, 2.65), 0.6, highlight=SHARED, color=MARK)
        c.text((x, 0.45), STRUT + name + r"\underline{olol}")
