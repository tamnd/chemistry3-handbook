"""F2, Chapter 9, fig:tlc-salicylic-and-aspirin. The two molecules from their records, with the part that differs in colour."""

from _f2_09 import page

from chb.figlib import WIDE, figure, molecules
from chb.figlib import chem as ch
from chb.figlib.tikz import Canvas

ACID = molecules.structure("structures/salicylic-acid.yaml")
ASPIRIN = molecules.structure("structures/aspirin.yaml")
assert dict(ch.atoms_of("C7H6O3")) == {"C": 7, "H": 6, "O": 3} and dict(ch.atoms_of("C9H8O4")) == {"C": 9, "H": 8, "O": 4}


def centred(c, p, mol, **kw):
    b = molecules.skeletal(Canvas(), mol, (0.0, 0.0), 0.85, **kw).box
    molecules.skeletal(c, mol, (p[0] - (b[0] + b[2]) / 2, p[1] - (b[1] + b[3]) / 2), 0.85, **kw)


@figure("f2-09-salicylic-and-aspirin", size=(WIDE, 2.2), kind="structure",
        alt="Two skeletal formulas. Salicylic acid is a ring of six with a group COOH and, beside it, an OH group in colour. Aspirin has the same ring and COOH group. In the place of the OH group it has an oxygen atom that is joined to a C=O group with a CH3 end, in colour.")
def salicylic_and_aspirin(c):
    page(c, WIDE, 2.2)
    centred(c, (2.7, 3.1), ACID, highlight=(10,))
    centred(c, (8.0, 3.1), ASPIRIN, highlight=(1, 2, 3, 4))
    c.text((2.7, 0.35), r"\strut salicylic acid", gap=0)
    c.text((8.0, 0.35), r"\strut aspirin", gap=0)
