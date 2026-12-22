"""F4, Chapter 6, fig:dep-ethane. Ethane in two positions, each from the side with wedges and from the end as a circle."""

import numpy as np
from _f4_06 import bond, clear, group, page, polar

from chb.figlib import FULL, figure, molecules


def side(c, o, left, right):
    a, b = np.asarray(o, float) - (0.5, 0), np.asarray(o, float) + (0.5, 0)
    c.segment(a, b, width=1.0)
    for p, groups in ((a, left), (b, right)):
        for angle, kind in groups:
            end = p + polar(angle, 0.85)
            box = group(c, end, "H")
            bond(c, p, end - clear(end, p, box) * polar(angle), kind)


@figure("f4-06-ethane-side-and-end", size=(FULL, 1.4), aspect="auto", kind="drawing",
        alt="Ethane twice. Staggered: from the side one plain bond points up at the left carbon and one down at the right one; "
            "from the end the six hydrogens are spread evenly. Eclipsed: both plain bonds point up, and from the end each "
            "back hydrogen is behind a front one.")
def ethane_side_and_end(c):
    page(c, FULL, 1.4, low=1.2)
    mol = molecules.structure("structures/ethane.yaml")
    up, down = ((110, "-"), (205, "w"), (245, "h")), ((-70, "-"), (25, "w"), (65, "h"))
    also_up = ((70, "-"), (-25, "w"), (-65, "h"))
    for x, right, angle, words in ((3.4, down, 60, "staggered"), (10.1, also_up, 0, "eclipsed")):
        side(c, (x - 1.5, 3.2), up, right)
        molecules.newman(c, mol, (1, 2), (0, 0), angle, at=(x + 1.6, 3.2), r=0.5)
        c.text((x, 1.55), words)
