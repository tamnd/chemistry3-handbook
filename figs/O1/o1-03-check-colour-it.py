"""O1, Chapter 3, fig:whe-check-colour. Five structures for the check question."""

from _o1_03 import molecules, page, put, words

from chb.figlib import FULL, figure

FIVE = [(molecules.structure("structures/dimethyl-ether.yaml"), [1, 2, 3], 0.9, 4.75), (molecules.structure("structures/methyl-ethanoate.yaml"), [3, 4], 5.4, 4.75),
        (molecules.structure("structures/propene.yaml"), [1, 2, 3], 9.7, 4.75), (molecules.structure("structures/methylamine.yaml"), None, 2.6, 1.6),
        (molecules.structure("structures/ethanol.yaml"), None, 7.6, 1.6)]


@figure("o1-03-check-colour-it", size=(FULL, 2.55), kind="structure",
        alt="Five Lewis structures with lone pairs. 1: CH3-O-CH3. 2: CH3-CO-O-CH3, with a double bond from carbon to one oxygen. 3: propene, CH3-CH=CH2. "
            "4: methylamine with two hydrogens on nitrogen. 5: ethanol with a hydrogen on oxygen.")
def colour_it(c):
    page(c, FULL, 2.55)
    for k, (mol, apart, x, y) in enumerate(FIVE, 1):
        d = put(c, lambda cc, p: molecules.lewis(cc, mol, p, h=apart), x, y)
        words(c, d.box[0] - 0.35, (d.box[1] + d.box[3]) / 2, f"{k}", "mutedtext")
