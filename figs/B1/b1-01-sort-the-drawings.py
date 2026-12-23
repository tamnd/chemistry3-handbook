"""B1, Chapter 1, fig:cel-sort-drawings. Eight molecules at pH 7.4 for the reader to sort into four families."""

from _b1 import STRUT, page
from _b1_01 import wavy

from chb.figlib import FULL, figure, molecules

COLOURS = "real"
# record, middle of the drawing, length of a bond in cm, atoms with a wavy line, letter and its place
SHOWN = (
    ("alpha-d-glucose", (1.75, 7.35), 0.5, (), "A", (0.1, 8.2)),
    ("alanine-zwitterion", (5.0, 7.35), 0.5, (), "B", (3.8, 8.2)),
    ("palmitate", (9.95, 7.3), 0.42, (), "C", (6.7, 8.2)),
    ("adenosine-monophosphate", (2.85, 4.25), 0.48, (), "D", (0.1, 5.35)),
    ("acetyl-alanine-methylamide", (7.2, 4.3), 0.5, (1, 10), "E", (5.75, 5.35)),
    ("uridine-chain-link", (11.4, 4.35), 0.48, (1, 15), "F", (9.2, 5.35)),
    ("maltose-ether", (2.7, 1.35), 0.48, (1, 17), "G", (0.1, 2.45)),
    ("tristearin", (9.75, 1.3), 0.34, (), "H", (5.75, 2.45)))

@figure("b1-01-sort-the-drawings", size=(FULL, 3.4), kind="structure",
        alt="Eight skeletal formulas with the letters A to H. A is a ring with five OH groups. B is a small molecule with a positive nitrogen group and a negative oxygen group on carbon atoms side by side. C is a long zigzag chain with a negative end. D has a phosphorus group, a ring with two OH groups and a double ring with nitrogen. E has two groups of carbon, oxygen, nitrogen and hydrogen, and wavy lines at both ends. F has a ring with an OH group, a flat ring with nitrogen, a phosphorus group and two wavy lines. G has two rings joined by an oxygen atom, many OH groups and two wavy lines. H has three long zigzag chains on a short middle piece.")
def f(c):
    page(c, FULL, 3.4)
    for name, (x, y), bond, waves, letter, place in SHOWN:
        mol = molecules.structure(f"structures/{name}.yaml")
        us, vs = [p[0] for p in mol.xy], [p[1] for p in mol.xy]
        at = (x + bond * (us[0] - (min(us) + max(us)) / 2), y + bond * (vs[0] - (min(vs) + max(vs)) / 2))
        d = molecules.skeletal(c, mol, at=at, bond=bond)
        for n in waves:
            wavy(c, d, n)
        c.text(place, STRUT + rf"\textbf{{{letter}}}", pos="right", gap=0)
