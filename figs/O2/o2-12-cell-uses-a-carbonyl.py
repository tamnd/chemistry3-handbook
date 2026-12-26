"""O2, Chapter 12, fig:amn-cell-way. A C-N bond from a haloalkane, and one from a C=O through C=N in the pocket of an enzyme."""

import numpy as np
from _o2_12 import OUT, PAIR, RICH, RIGHT, WRONG, _smooth, bond, dots, page, panel, tint, way, words

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 2.95


def middle(c, x, y, top, order, colour="ink", h=False):
    """A carbon atom with two groups R and the atom top over it, by one or two bonds."""
    p = np.array([x, y])
    for s, t in ((-1, "R"), (1, "R'")):
        bond(c, p, p + (0.55 * s, -0.32), cut=(0, 0.0))
        words(c, x + 0.76 * s, y - 0.44, rf"$\mathrm{{{t}}}$")
    bond(c, p, p + (0, 0.62), order, cut=(0, 0.02), colour=colour)
    words(c, x, y + 0.85, rf"$\mathrm{{{top}}}$", colour)
    if h:
        bond(c, p, p + (0, -0.5), colour=RICH)
        words(c, x, y - 0.72, r"$\mathrm{H}$", RICH)


@figure("o2-12-cell-uses-a-carbonyl", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Two rows. Above, ammonia and a chain with bromine give an amine, and a dashed arrow goes on from it to more products. Below, in the outline of an enzyme, a molecule with C=O takes ammonia and loses "
            "water, so that a C=N is there. A hydride goes to the carbon atom, and the amine at the end has no C=O. The row ends with a hook.")
def cell(c):
    page(c, FULL, H)
    panel(c, 0.1, 5.05, 13.36, 7.35, WRONG, 0.96)
    y = 6.15
    words(c, 0.9, y, r"$\mathrm{NH_3}$", PAIR)
    dots(c, (0.77, y), (0.77, 0), 0.31)
    words(c, 1.75, y, r"$+$")
    words(c, 2.8, y, r"$\mathrm{R{-}Br}$", RICH)
    way(c, 3.8, y, 1.3)
    words(c, 6.1, y, r"$\mathrm{R{-}NH_2}$", PAIR)
    dots(c, (6.16, y), (6.16, 0), 0.31)
    c.path([(7.1, y), (8.4, y)], color=WRONG, width=1.2, arrow="->", dash="dashed")
    words(c, 9.4, y, r"$\mathrm{R_2NH}$", WRONG)
    c.path([(10.25, y), (11.3, y)], color=WRONG, width=1.2, arrow="->", dash="dashed")
    words(c, 12.2, y, "and on", WRONG)
    q = np.array([(0.45, 2.4), (0.9, 4.2), (3.4, 4.65), (6.7, 4.4), (10.0, 4.65), (12.6, 4.2), (13.1, 2.4), (12.5, 0.75), (9.2, 0.35), (6.7, 0.6), (4.0, 0.35), (1.0, 0.75), (0.45, 2.4)])
    c.polygon(_smooth(np.vstack([q[-2], q, q[1]]))[10:-10], color=RIGHT, width=1.3, fill=tint(RIGHT, 0.92), layer=FILL)
    words(c, 6.75, 4.0, "enzyme", RIGHT)
    y = 2.3
    middle(c, 1.75, y, "O", 2, RICH)
    way(c, 3.0, y + 0.15, 1.75, above=r"$+\,\mathrm{NH_3}$", below=r"$-\,\mathrm{H_2O}$")
    middle(c, 6.1, y, "NH", 2, OUT)
    way(c, 7.4, y + 0.15, 1.9, above=r"$+\,\mathrm{H^-},\ \mathrm{H^+}$", below="hydride")
    middle(c, 10.6, y, "NH_2", 1, PAIR, True)
    words(c, 12.25, y + 0.2, "stop", RIGHT)
