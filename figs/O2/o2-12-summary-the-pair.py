"""O2, Chapter 12, fig:amn-summary. Four places for the pair of a nitrogen atom."""

import math

from _o2_12 import BUSY, FILL, PAIR, PROTON, RICH, bond, dots, lines, page, panel, sticks, tint, words

from chb.figlib import FULL, figure

H = 2.35
CARDS = (("free", ("takes a proton,", "passes the fat"), PAIR), ("in a ring", ("a weak base,", "4 to 5"), BUSY), ("in a C=O", ("hardly a base,", "below 0"), RICH), ("used up", ("a salt,", "stays in water"), PROTON))


@figure("o2-12-summary-the-pair", size=(FULL, H), aspect="auto", kind="story",
        alt="Four cards. Free: a nitrogen atom with three groups and two dots, takes a proton and passes the fat. In a ring: NH2 on benzene with a pale band from the pair over the whole ring, a weak base. In a C=O: NH2 beside C=O with "
            "a pale band over N, C and O, hardly a base. Used up: a nitrogen atom with three groups, H and a plus, a salt that stays in water.")
def summary(c):
    page(c, FULL, H)
    for k, (head, say, colour) in enumerate(CARDS):
        x = 0.1 + 3.35 * k
        panel(c, x, 0.1, x + 3.2, 5.85, colour, 0.95)
        words(c, x + 1.6, 5.4, head, colour)
        lines(c, x + 1.6, 0.82, say)
    for x, ion in ((1.7, False), (11.75, True)):
        y = 3.1
        for a in (210, 270, 330):
            u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
            bond(c, (x, y), (x + 0.75 * u[0], y + 0.75 * u[1]), cut=(0.23, 0))
            words(c, x + 0.95 * u[0], y + 0.95 * u[1], r"$\mathrm{R}$")
        words(c, x, y, r"$\mathrm{N}$", PAIR if not ion else PROTON)
        if ion:
            bond(c, (x, y), (x, y + 0.7), cut=(0.23, 0), colour=PROTON)
            words(c, x, y + 0.92, r"$\mathrm{H}$", PROTON)
            words(c, x + 0.32, y + 0.25, r"$+$", PROTON)
        else:
            dots(c, (x, y), (x, 0), 0.34)
    p = sticks(c, 5.05, 2.6, 6, (0, 2, 4), bondlength=0.72)
    bond(c, p[0], (5.05, 3.85))
    words(c, 5.16, 4.1, r"$\mathrm{NH_2}$", BUSY)
    dots(c, (4.98, 4.1), (4.98, 0), 0.32)
    c.path([(5.0, 4.1), p[0]], color=tint(PAIR, 0.75), width=13, layer=FILL)
    c.polygon(p, color=tint(PAIR, 0.75), width=9, fill=tint(PAIR, 0.75), layer=FILL)
    x, y = 8.2, 2.95
    bond(c, (x, y), (x - 0.62, y - 0.36))
    bond(c, (x, y), (x, y + 0.75), 2)
    words(c, x, y + 1.0, r"$\mathrm{O}$", RICH)
    bond(c, (x, y), (x + 0.5, y - 0.29))
    words(c, x + 0.6, y - 0.45, r"$\mathrm{NH_2}$", PAIR, pos="right")
    dots(c, (x + 0.77, y - 0.45), (x + 0.77, 9), 0.3)
    c.path([(x + 0.77, y - 0.45), (x, y), (x, y + 1.0)], color=tint(PAIR, 0.75), width=13, layer=FILL)
