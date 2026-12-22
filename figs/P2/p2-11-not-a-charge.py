"""P2, Chapter 11, fig:ele-not-a-charge. Water with its oxidation numbers, and with charges from its measured dipole."""

import math

from _p2_11 import ANGLE, Q_H, R_OH, signed

from chb.figlib import WIDE, figure
from chb.figlib import elements as el

S = 1.9                                                    # cm for one angstrom
H = [(k * R_OH * S * math.sin(math.radians(ANGLE / 2)), -R_OH * S * math.cos(math.radians(ANGLE / 2))) for k in (-1, 1)]
assert abs(math.dist(*H) / S - 1.515) < 0.002              # the two hydrogen nuclei, in angstrom


@figure("p2-11-not-a-charge", size=(WIDE, 2.1), kind="structure",
        alt="Two pictures of one water molecule in its true shape. On the left the oxidation numbers: oxygen minus two, "
            "each hydrogen plus one. On the right the charges that give the measured dipole moment: oxygen minus 0.66, "
            "each hydrogen plus 0.33.")
def not_a_charge(c):
    for x, words, o, h in ((0, "oxidation numbers", signed(-2), signed(1)),
                           (5.6, "charges from the dipole", f"−{2 * Q_H:.2f}", f"+{Q_H:.2f}")):
        for p in H:
            c.segment((x, 0), (x + p[0], p[1]), color="muted", width=2.6)
        el.atom(c, (x, 0), "O", r=0.5)
        for p in H:
            el.atom(c, (x + p[0], p[1]), "H", r=0.36)
            c.text((x + p[0], p[1] - 0.72), h)
        c.text((x, 0.85), o)
        c.text((x, -2.55), words)
