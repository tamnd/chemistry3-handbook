"""O2, Chapter 12, fig:amn-two-numbers. The proton of ammonia and the proton of the ammonium ion, each with its number."""

import numpy as np
from _o2_12 import CENTRE, PAIR, PROTON, charge, dots, page, panel, tag, tint, way, words

from chb.figlib import FULL, figure

H = 2.35


def nh(c, x, y, angles, hot=None, pair=None, plus=False, minus=False):
    """A nitrogen atom with an H at each angle. hot is the H in colour."""
    for a in angles:
        u = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
        ink = PROTON if a == hot else "ink"
        if a == hot:
            c.circle((x, y) + 0.93 * u, 0.25, n=40, color=PROTON, fill=tint(PROTON, 0.8), width=0.9)
        c.path([(x, y) + 0.2 * u, (x, y) + 0.68 * u], color="ink", width=1.1)
        words(c, *((x, y) + 0.93 * u), r"$\mathrm{H}$", ink)
    words(c, x, y, r"$\mathrm{N}$", PAIR if pair is not None else "ink")
    for a in pair or ():
        dots(c, (x, y), (x - np.cos(np.radians(a)), y - np.sin(np.radians(a))), 0.3)
    if plus or minus:
        charge(c, x + 0.36, y + 0.36, "+" if plus else "-", PROTON if plus else PAIR, 0.14)


@figure("o2-12-two-numbers-one-amine", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two boxes. On the left ammonia with one of its three protons in colour, an arrow, and the ion NH2 minus with two pairs, with the number 35. On the right the ammonium ion with one of its four "
            "protons in colour, an arrow, and ammonia with its pair, with the number 9.25.")
def two(c):
    page(c, FULL, H)
    for x0, number, say in ((0.1, "35", "ammonia gives a proton"), (6.83, "9.25", "the ammonium ion gives a proton")):
        panel(c, x0, 0.8, x0 + 6.53, 5.7, "muted", 0.95)
        words(c, x0 + 3.26, 0.38, say)
        tag(c, x0 + 3.26, 4.95, number, PROTON, 0.52 if len(number) > 2 else 0.42)
        way(c, x0 + 2.75, 2.75, 1.0)
    nh(c, 1.5, 2.75, (180, 300, 45), 45, (110,))
    nh(c, 5.15, 2.75, (180, 300), None, (110, 20), minus=False)
    charge(c, 5.65, 3.2, "-", PAIR, 0.14)
    nh(c, 8.3, 2.75, (180, 270, 0, 90), 90, None, plus=True)
    nh(c, 11.95, 2.75, (180, 270, 0), None, (90,))
    words(c, 3.36, 1.2, "hardly ever in water", "muted")
    words(c, 10.09, 1.2, "half of them at pH 9.25", CENTRE)
