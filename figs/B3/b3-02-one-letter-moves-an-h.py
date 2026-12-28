"""B3, Chapter 2, fig:dhm-moving-h. G in its usual form, and in the rare form in which the H of the ring nitrogen has gone to the oxygen. The rare form makes three bonds with T in the frame of a right pair."""

import numpy as np
from _b3 import DNA, WRONG, page, tint
from _b3_01 import panel, words
from _b3_02 import RARE, SOFT, base, bond, dots, frame, group
from chb.figlib import FULL, figure


@figure("b3-02-one-letter-moves-an-h", size=(FULL, 2.75), aspect="auto", kind="mechanism",
        alt="Left, G with a double bond to its oxygen and an H, in red, on the nitrogen of the ring. A double arrow leads to the rare form at the right. There the red H sits on the oxygen, the nitrogen of the ring is free, and three dotted lines join this G to T.")
def one_letter_moves_an_h(c):
    page(c, FULL, 2.75)
    s, y = 0.47, 3.8
    panel(c, 0.1, 0.15, 5.0, 6.85, pale=0.97)
    panel(c, 6.4, 0.15, 13.35, 6.85, pale=0.97)
    words(c, 2.55, 0.6, "G, the usual form")
    words(c, 9.9, 0.6, "G, the rare form, with T")
    base(c, "G", frame((3.55, y), s), tint(DNA, 0.88), hot=("N1",))
    c.arrow((5.3, 3.95), (6.1, 3.95), color="ink", width=1.2)
    c.arrow((6.1, 3.7), (5.3, 3.7), color="ink", width=1.2)
    g = base(c, "G", frame((9.85, y), s), tint(DNA, 0.88), bonds=RARE["G"], gives=("N2",))
    t = base(c, "T", frame((9.85, y), s, True), tint(SOFT, 0.85))
    u = t["O4"] - g["O6"]
    h = g["O6"] + 0.98 * s * u / np.linalg.norm(u)
    bond(c, g["O6"], h, 0.16, 0.16, WRONG, 1.2)
    group(c, h, "H", colour=WRONG)
    dots(c, h, t["O4"], a=0.13, b=0.13)
    dots(c, g["N1"], t["HN3"], a=0.13, b=0.13)
    dots(c, g["HN2"], t["O2"], a=0.13, b=0.13)
