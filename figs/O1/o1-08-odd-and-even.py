"""O1, Chapter 8, fig:sub-odd-and-even. One molecule of 2-iodooctane after none, one, two and three acts that turn it."""

import numpy as np
from _o1_08 import CENTRE, HAND, IN, TURNED, arrow, ball, page, tint, words

from chb.figlib import FULL, figure

IODINE = ("#B45309", "#1F2937", "#7C3AED", "#15803D")


def molecule(c, x, y, side, k):
    """The centre with iodine on the right (side 1) or on the left (-1); the picture for -1 is the mirror image of the one for 1."""
    p = lambda a, b: np.array([x + side * a, y + b])
    o = p(0, 0)
    c.segment(o, p(-0.45, 0.85), color="ink", width=1.4)
    n = np.array([0.0, 1.0])
    q = p(-0.85, -0.5)
    c.polygon([o, q + 0.13 * n, q - 0.13 * n], fill="ink", color=None)
    for t in np.linspace(0.3, 1, 6):
        m = o + t * (p(-0.2, -0.95) - o)
        c.segment(m - [0.13 * t, 0], m + [0.13 * t, 0], color="ink", width=0.9)
    c.segment(o, p(0.95, 0), color="ink", width=1.4)
    ball(c, o, 0.17, CENTRE)
    words(c, *p(-0.5, 1.1), r"$\mathrm{CH_3}$")
    words(c, *p(-0.92, -0.85), "chain")
    words(c, *p(-0.14, -1.22), r"$\mathrm{H}$")
    ball(c, p(1.05, 0), 0.3, IODINE[k], str(k + 1))


@figure("o1-08-odd-and-even", size=(FULL, 2.1), kind="drawing",
        alt="Four pictures of one molecule with a carbon atom in the middle and a CH3 group, a chain, a hydrogen atom and iodine around it. At the start "
            "iodine 1 is on the right. After one act iodine 2 is on the left and the picture is the mirror image. After two acts iodine 3 "
            "is on the right again and the molecule has the first hand. After three acts iodine 4 is on the left and the molecule is turned.")
def odd_and_even(c):
    page(c, FULL, 2.1)
    for k in range(4):
        x, side = 1.75 + 3.33 * k, 1 if k % 2 == 0 else -1
        colour = HAND if side == 1 else TURNED
        c.rounded_rect(x - 1.52, 0.95, x + 1.52, 4.75, 0.12, fill=tint(colour, 0.93), color=colour, width=0.8)
        molecule(c, x - 0.05 * side, 2.9, side, k)
        words(c, x, 5.05, ("at the start", "after 1 act", "after 2 acts", "after 3 acts")[k])
        words(c, x, 0.55, "first hand" if side == 1 else "turned", colour)
        if k < 3:
            arrow(c, (x + 1.54, 2.9), (x + 1.8, 2.9), IN)
