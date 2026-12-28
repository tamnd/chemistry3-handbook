"""B3, Chapter 3, fig:pkg-acetyl. The end of a lysine of a tail, free with its plus and with an acetyl group as an amide without a charge."""

import numpy as np
from _b3 import PROTEIN, WRONG, page
from _b3_01 import lines, panel, words
from _b3_02 import bond, group
from chb.figlib import FULL, figure


def arm(c, x, y, step=0.62):
    """The four CH2 of a lysine as a zigzag from the thread; gives the place of its nitrogen."""
    p = [(x + step * k, y + (0.36 if k % 2 else 0)) for k in range(6)]
    c.path([(x, y - 0.95), (x, y + 0.95)], color=PROTEIN, width=5)
    for a, b in zip(p[:-2], p[1:-1], strict=True):
        c.segment(a, b, color="ink", width=1.2)
    bond(c, p[4], p[5], 0, 0.2, width=1.2)
    return np.array(p[5])


@figure("b3-03-acetyl-on-lysine", size=(FULL, 1.85), aspect="auto", kind="structure",
        alt="Left: a chain of four carbon atoms on the thread of the protein ends in NH3 with a plus, charge plus one. An arrow with the words acetyl-CoA in leads to the right. There the nitrogen has one H and holds a carbon with a double bond to oxygen and a CH3, both in red. Its charge is zero.")
def acetyl(c):
    page(c, FULL, 1.85)
    panel(c, 0.1, 0.1, 5.35, 4.6, pale=0.97)
    panel(c, 7.55, 0.1, 13.35, 4.6, pale=0.97)
    n = arm(c, 0.55, 2.5)
    group(c, n, "NH3")
    c.text((n[0] + 0.66, n[1] + 0.17), "$+$", color=WRONG, gap=0)
    words(c, 2.75, 0.55, "charge +1")
    n = arm(c, 8.0, 2.5)
    group(c, n, "N")
    h = n + (0, 0.62)
    bond(c, n, h, 0.17, 0.17, width=1.2)
    group(c, h, "H")
    k = n + (0.6, -0.36)
    bond(c, n, k, 0.19, 0, WRONG, 1.4)
    o = k + (0, -0.72)
    for s in (1, -1):
        c.segment(k + (0.045 * s, 0), o + (0.045 * s, 0.17), color=WRONG, width=1.3)
    group(c, o, "O", colour=WRONG)
    e = k + (0.62, 0.36)
    bond(c, k, e, 0, 0.17, WRONG, 1.4)
    group(c, e, "CH3", colour=WRONG)
    words(c, 10.45, 0.55, "charge 0")
    c.arrow((5.55, 2.55), (7.35, 2.55), color="ink", width=1.4)
    words(c, 6.45, 2.95, "acetyl-CoA")
    lines(c, 6.45, 2.15, ("CoA and", "a proton leave"), colour="mutedtext")
