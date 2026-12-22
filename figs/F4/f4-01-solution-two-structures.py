"""F4, Chapter 1, fig:nam-two-structures. One name made of counts, and two molecules that it fits: ethanol and dimethyl ether."""

from _f4_ions import ion
from _f4_names import MINUS, STRUT, card, page

from chb.figlib import FULL, figure, molecules

ETHANOL, ETHER = molecules.structure("structures/ethanol.yaml"), molecules.structure("structures/dimethyl-ether.yaml")
assert ETHANOL.formula == ETHER.formula


@figure("f4-01-solution-two-structures", size=(FULL, 2.35), aspect="auto", kind="structure",
        alt="The name dicarbon hexahydrogen oxide with two arrows, to the Lewis structures of ethanol, a liquid, and dimethyl ether, a "
            "gas. Both have two carbon atoms, six hydrogen atoms and one oxygen atom.")
def solution_two_structures(c):
    page(c, FULL, 2.35)
    card(c, 6.73, 5.5, "dicarbon hexahydrogen oxide", 5.2)
    for x, name, words in ((3.0, "ethanol", "ethanol, a liquid"), (10.4, "dimethyl-ether", "dimethyl ether, a gas")):
        c.arrow((6.73 + 0.35 * (x - 6.73), 5.12), (x + (6.73 - x) * 0.2, 4.35), color=MINUS)
        ion(c, name, x, 2.6, bond=0.95)
        c.text((x, 0.4), STRUT + words)
