"""O1, Chapter 3, fig:whe-problem-order. Five acids to put in order."""

from _o1_03 import molecules, page, pka, put, words
from _o1_numbers import PKA

from chb.figlib import FULL, figure

FIVE = [("A", molecules.structure("structures/phenol.yaml"), "phenol"), ("B", molecules.structure("structures/ethanol.yaml"), "ethanol"),
        ("C", molecules.structure("structures/chloroethanoic-acid.yaml"), "chloroethanoic acid"),
        ("D", molecules.structure("structures/benzenethiol.yaml"), "benzenethiol"),
        ("E", molecules.structure("structures/2-2-2-trifluoroethanol.yaml"), "2,2,2-trifluoroethanol")]
assert pka("chloroethanoic acid") < pka("benzenethiol") < pka("phenol") < pka("2,2,2-trifluoroethanol") < PKA["ethanol"][0]


@figure("o1-03-problem-order-five", size=(FULL, 1.6), kind="structure",
        alt="Five skeletal formulas. A: a benzene ring with OH. B: ethanol. C: a CH2 group with chlorine beside a COOH group. D: a benzene ring with SH. "
            "E: a CF3 group on a CH2 group with OH.")
def order(c):
    page(c, FULL, 1.6)
    for (letter, mol, name), x in zip(FIVE, (0.3, 2.7, 4.7, 7.85, 9.95), strict=True):
        words(c, x, 3.6, letter)
        d = put(c, lambda cc, p, mol=mol: molecules.skeletal(cc, mol, p, bond=0.72), x + 0.1, 2.1)
        words(c, (d.box[0] + d.box[2]) / 2, 0.4, name, "mutedtext", size="footnotesize")
