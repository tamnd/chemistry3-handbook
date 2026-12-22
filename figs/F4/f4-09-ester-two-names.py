"""F4, Chapter 9, fig:grp-ester-cut. The name of ethyl butanoate from the two sides of a cut. The moving figure is
interactive/ester-builder."""

import numpy as np
from _f4_groups import GREY, KINDS, bent, glow, has, page, skeleton
from _f4_tags import tag

from chb.figlib import FULL, figure, molecules

# atoms: 1 to 4 the chain with the C of the C=O, 5 its O, 6 the O between, 7 and 8 the other chain
MOL = bent(has(molecules.structure("structures/ethyl-butanoate.yaml"), "ester"), 30, -30, 30, 90, -30, 30, -30)
ACID, REST = (1, 2, 3, 4, 5, 6), (7, 8)


@figure("f4-09-ester-two-names", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="The skeleton of ethyl butanoate with a dashed line through the bond between O and the chain of two carbons. The "
            "four carbons with the C=O and both oxygens are on the acid side, and the two other carbons on the side of the "
            "oxygen. Lines lead from the two sides to the two words of the name: butanoate for the acid side, ethyl for the "
            "other.")
def ester_two_names(c):
    page(c, FULL, 2.2)
    d = skeleton(c, MOL, (6.73, 4.0), 1.0)
    glow(c, d, ACID, KINDS["ester"].colour, 0.24, 0.8)
    glow(c, d, REST, GREY, 0.24, 0.8)
    p, q = d.atom(6), d.atom(7)
    m, v = (p + q) / 2, (q - p) / np.hypot(*(q - p))
    n = np.array([-v[1], v[0]])
    c.segment(tuple(m + 0.75 * n), tuple(m - 0.75 * n), color="#BE123C", width=1.6, dash="dashed")
    y = 1.05
    a = tag(c, 4.0, y, "ethyl", 1.35, GREY, note="2 carbons on the oxygen")
    b = tag(c, a + 1.75, y, "butan", 1.5, KINDS["ester"].colour)
    tag(c, b, y, r"\textbf{oate}", 1.2, KINDS["ester"].colour)
    c.text((a + 3.1, y - 0.26), "4 carbons with the C=O", color=KINDS["ester"].colour)
    c.arrow(tuple(d.atom(8) + [0.0, -0.4]), (4.8, y + 0.75), color=GREY, width=0.9)
    c.arrow(tuple(d.atom(2) + [0.0, -0.4]), (7.9, y + 0.75), color=KINDS["ester"].colour, width=0.9)
