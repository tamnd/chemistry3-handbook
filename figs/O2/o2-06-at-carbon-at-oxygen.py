"""O2, Chapter 6, fig:alp-at-c-at-o. One enolate, one partner R, and two products."""

import numpy as np
from _o2 import CENTRE, IN, page, put
from _o2_01 import S3 as S
from _o2_01 import say, shape
from _o2_06 import HOP, halo

from chb.figlib import FULL, figure, molecules

H = 2.6
P = [(-S, -0.5), (0, 0), (0, 1), (S, -0.5)]
ION = shape("enolate of acetone", "C=C([O-])C", P)
AT_C = shape("the new bond at carbon", "CCC(=O)C", [(-2 * S, 0), *P])          # the first atom is the place of R
AT_O = shape("the new bond at oxygen", "COC(=C)C", [(S, 1.5), P[2], P[1], P[0], P[3]])


@figure("o2-06-at-carbon-at-oxygen", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left, the enolate of acetone with C=C and O minus, plus a partner R. Two arrows lead to the right. Above, R is bonded to the alpha carbon and C=O is there. Below, R is bonded to oxygen and C=C stays. The new bond is blue in both.")
def two(c):
    page(c, FULL, H)
    b = 0.95
    d = put(c, lambda cc, p: molecules.skeletal(cc, ION, p, b, pairs=(3,)), 0.4, 3.35)
    halo(c, d.atom(1), CENTRE, 0.24)
    halo(c, d.atom(3), HOP, 0.34)
    say(c, 2.75, 3.2, "+")
    c.label((3.4, 3.2), r"\mathrm{R}", pos="center", color=IN)
    for up in (1, -1):
        c.path([(4.2, 3.2 + 0.2 * up), (5.8, 3.2 + 1.2 * up)], color="ink", width=0.9, arrow="->")
    for m, x, y, near, colour in ((AT_C, 6.75, 4.95, 2, CENTRE), (AT_O, 6.75, 1.55, 2, HOP)):
        d = put(c, lambda cc, p, m=m: molecules.skeletal(cc, m, p, b), x, y)
        r, a = np.array(d.atom(1)), np.array(d.atom(near))
        u = (r - a) / b
        c.segment(a + (0.22 if m is AT_O else 0) * u, r, color=IN, width=2.4)
        c.label(r + 0.22 * u, r"\mathrm{R}", pos="center", color=IN)
        halo(c, a, colour, 0.24)
    say(c, 9.6, 4.85, "at carbon: C=O is back", CENTRE, "right")
    say(c, 9.6, 1.45, "at oxygen: C=C stays", HOP, "right")
