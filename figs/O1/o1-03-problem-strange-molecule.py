"""O1, Chapter 3, fig:whe-problem-strange. A molecule made up for the problem, with four kinds of hydrogen."""

from _o1_03 import hydrogens, page, put, tag

from chb import molecule as mo
from chb.figlib import figure, molecules

W, H = 4.6, 2.1
MOL = mo.read("OC(=O)CCc1cc(CCC#C)ccc1O")        # made up, so it has no record in structures/; the layout is that of rdkit, stretched at C#C
MOL.xy = [(-3.469, -1.678), (-2.469, -1.678), (-1.969, -2.544), (-1.969, -0.812), (-0.969, -0.812), (-0.469, 0.054), (0.531, 0.054), (1.031, 0.92),
          (2.031, 0.92), (2.531, 0.054), (3.531, 0.054), (4.531, 0.054), (0.531, 1.786), (-0.469, 1.786), (-0.969, 0.92), (-1.969, 0.92)]
LETTER = {1: "b", 16: "c", 12: "a", 9: "d"}


@figure("o1-03-problem-strange-molecule", size=(W, H), kind="structure",
        alt="A benzene ring with three groups. An O-H group, with its hydrogen marked c. A chain of two carbon atoms with a group COOH, its hydrogen marked b. "
            "A chain of two carbon atoms with a triple bond at its end, the last hydrogen marked a, and one hydrogen on the chain marked d.")
def strange(c):
    page(c, W, H)
    order = tuple(LETTER)
    full = MOL.with_hydrogens(order)
    end = dict(hydrogens(MOL, order))[12]
    full.xy[end - 1] = (5.4, 0.054)                      # C-C-H of the triple bond on one line
    d = put(c, lambda cc, p: molecules.skeletal(cc, full, p, bond=0.95), 0.7, 2.65)
    seen = set()
    for atom, h in hydrogens(MOL, order):
        if atom not in seen:
            tag(c, d, h, LETTER[atom], (0.19, 0.04) if LETTER[atom] == "c" else (0.17, -0.16))
        seen.add(atom)
