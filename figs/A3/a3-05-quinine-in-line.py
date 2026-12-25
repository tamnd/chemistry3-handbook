"""A3, Chapter 5, fig:glw-quinine. Quinine with a proton on each nitrogen atom, from its record."""

from dataclasses import replace
from chb import molecule as mo

from _a3_05 import FULL, page

from chb.figlib import figure, models, molecules


@figure("a3-05-quinine-in-line", size=(FULL, 3.0), kind="structure",
        alt="The skeletal formula of quinine with a proton on each of its two nitrogen atoms, each with a plus sign. The two "
            "flat rings that share a side are marked in green. They carry an oxygen atom with a methyl group. A carbon atom "
            "with an OH group joins them to a small cage that holds the second nitrogen atom and a double bond at one end.")
def fig(c):
    page(c, FULL, 3.0)
    plain = molecules.structure("structures/quinine.yaml")
    acid = plain.smiles.replace("ccc2nccc(", "ccc2[nH+]ccc(").replace("CCN3C", "CC[NH+]3C")
    mol = replace(mo.read(acid), xy=plain.xy)
    assert sum(a.charge for a in mol.atoms) == 2 and len(mol.atoms) == len(plain.atoms)
    bond = 0.86
    xs, ys = [p[0] - mol.xy[0][0] for p in mol.xy], [p[1] - mol.xy[0][1] for p in mol.xy]
    at = (6.73 - bond * (min(xs) + max(xs)) / 2, 3.4 - bond * (min(ys) + max(ys)) / 2)
    molecules.skeletal(c, mol, at=at, bond=bond, highlight=(3, 4, 5, 6, 7, 8, 9, 10, 23, 24))
