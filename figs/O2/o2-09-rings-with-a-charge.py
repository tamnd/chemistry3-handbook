"""O2, Chapter 9, fig:bnz-charges. A ring of five that gives away a proton, and a ring of seven that gives away a hydrogen atom with its pair."""

import numpy as np
from _o2_09 import BRICK, IN, OUT, charge, filling, ladder, out, page, polygon_levels, sticks, way, words

from chb.figlib import FULL, figure

H = 3.1


@figure("o2-09-rings-with-a-charge", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two rows. Cyclopentadiene loses a proton and becomes a flat ring of five with a minus charge. Cycloheptatriene loses a hydrogen atom together with its pair of electrons and becomes "
            "a flat ring of seven with a plus charge. Beside both rings are their levels: three of them are full, and all six electrons have a partner.")
def rings(c):
    page(c, FULL, H)
    for y, n, d, sign, colour, gone, count in ((5.9, 5, (1, 3), "-", IN, r"$-\,\mathrm{H^+}$", r"$2 \times 2 + 2 = 6$"),
                                               (2.0, 7, (1, 3, 5), "+", OUT, r"$-\,\mathrm{H^-}$", r"$3 \times 2 + 0 = 6$")):
        b = 0.85 if n == 5 else 0.76
        p = sticks(c, 1.6, y, n, d, bondlength=b, width=1.3)
        for t in (38, -38):
            out(c, p[0], (1.6, y), "H", 0.42, turn=t, room=0.2)
        way(c, 3.15, y, 1.35, above=gone)
        p = sticks(c, 6.1, y, n, d, bondlength=b, width=1.3, fill=BRICK)
        q = np.asarray(p[0])
        charge(c, q[0], q[1] + 0.32, sign, colour)
        words(c, 6.1, y - 1.5, count, BRICK)
        lv = polygon_levels(n)
        x = 10.6
        c.path([(8.5, y - 0.1), (12.7, y - 0.1)], color="muted", width=0.8, dash="dotted")
        ladder(c, x, y - 0.1, lv, filling(lv, 6), 0.8, 0.72, 0.2, high=0.38)
