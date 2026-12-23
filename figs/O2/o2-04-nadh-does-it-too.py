"""O2, Chapter 4, fig:gri-nadh. The ring of NADH gives a hydride to pyruvate, and a group of the enzyme gives the proton."""

import numpy as np
from _o2 import move, page, state
from _o2_04 import go, phenyls, say

from chb.figlib import FULL, figure, molecules

H = 3.35


@figure("o2-04-nadh-does-it-too", size=(FULL, H), kind="mechanism",
        alt="The ring of NADH with R on its nitrogen atom, pyruvate, and a ring with nitrogen that belongs to the enzyme. Five arrows: the pair of nitrogen comes into the ring, the double bond moves, "
            "the pair of a C-H bond goes with hydrogen to the middle carbon atom of pyruvate, the pair of C=O takes a proton from the ring of the enzyme, and the pair of that N-H bond stays on nitrogen. "
            "Below, the flat ring NAD plus and lactate.")
def nadh(c):
    page(c, FULL, H)
    m = molecules.mechanism("mechanisms/nadh-model-and-pyruvate.yaml")
    d, at = state(c, m, 1, 0.75, 6.2, bond=0.84)
    index = m.states[0].index
    phenyls(c, d, (index[7] + 1,), r"\mathrm{R}")
    p = np.asarray(at(24))
    say(c, p[0] + 0.1, p[1] + 0.02, "enzyme", "mutedtext", "right")
    say(c, 0.4, 8.1, "NADH", pos="right")
    say(c, *(np.asarray(at(13)) + [-0.55, -0.62]), "pyruvate", "mutedtext")
    go(c, 0.4, 1.55, 1.5)
    move(c, "A", 1.1, 1.98)
    d, at = state(c, m, 2, 2.9, 1.75, bond=0.84)
    index = m.states[1].index
    phenyls(c, d, (index[7] + 1,), r"\mathrm{R}")
    say(c, 9.95, 1.8, "the ring is calm now,", "mutedtext", "right")
    say(c, 9.95, 1.35, "and lactate is made", "mutedtext", "right")
