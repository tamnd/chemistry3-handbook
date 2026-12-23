"""O1, Chapter 4, fig:psh-eight-refused. Eight drawings that the questions of the account refuse. The moving figure
wrong-arrow-doctor has the same eight."""

import numpy as np

from _o1_04 import WRONG, bent, lone, page, part, state, step, words

from chb.figlib import FULL, figure

H = 2.05
WIDE = 13.46 / 4


def wrong(c, p, q, rise=0.35):
    bent(c, p, q, rise, WRONG, width=1.1)


def sent(c, x, y, pairs, sign):
    """The step of hydroxide and chloromethane in letters: the particles before, and under them the particles after. Around
    the chlorine that has left stand as many pairs as the drawing gives it."""
    words(c, x, y + 0.4, r"$\mathrm{HO^- + CH_3Cl}$")
    c.path([(x - 1.5, y - 0.45), (x - 1.0, y - 0.45)], width=0.8, arrow="->")
    words(c, x - 0.1, y - 0.45, r"$\mathrm{CH_3OH\;+}$")
    cl = np.array([x + 0.97, y - 0.45])
    words(c, *cl, r"$\mathrm{Cl}$")
    for a in (90, 270, 0, 180)[:pairs]:
        u = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
        for t in (-0.06, 0.06):
            c.circle(cl + (0.24 if a % 180 else 0.27) * u + t * np.array([-u[1], u[0]]), 0.03, fill="ink", color=None)
    if sign:
        words(c, cl[0] + 0.4, cl[1] + 0.2, "$-$")


def one(c, k, x, y):
    """The drawing k with the middle of its field at (x, y)."""
    if k == 1:                                                               # from a proton
        m = step("ammonia-and-oxonium")
        d, at = state(c, m, 1, x - 1.3, y, bond=0.57, arrows=False)
        wrong(c, at(5) + [-0.18, 0.1], at(2) + [0.3, 0.1], -0.3)
    elif k == 2:                                                             # from the plus sign
        m = step("chloride-and-tertiary-cation")
        d, at = state(c, m, 1, x - 1.0, y, bond=0.7, arrows=False)
        wrong(c, at(2) + [-0.2, 0.08], lone(d, m, 1, 5, at(2)) + [0.1, 0.05], -0.3)
    elif k == 3:                                                             # into the empty paper
        m = step("tertiary-chloride-opens")
        d, at = state(c, m, 1, x - 0.8, y - 0.1, bond=0.7, arrows=False)
        wrong(c, (at(2) + at(5)) / 2 + [0, 0.07], at(5) + [0.5, 1.0], 0.4)
    elif k == 4:                                                             # from the empty paper
        m = step("ethene-and-proton")
        d, at = state(c, m, 1, x - 1.1, y - 0.15, bond=0.85, letters=(1, 2), arrows=False)
        wrong(c, at(1) + [1.15, 0.95], at(3) + [0.25, 0], 0.3)
    elif k == 5:                                                             # to nitrogen with four bonds
        m = step("ammonia-and-oxonium")
        d, at = state(c, m, 2, x - 1.25, y, bond=0.6, arrows=False)
        wrong(c, lone(d, m, 2, 6, at(2)) + [-0.05, 0.08], np.asarray(at(2)) + [0.13, -0.22], 0.45)
    elif k == 6:                                                             # no second arrow
        state(c, part("hydroxide-and-chloromethane", 1), 1, x - 1.5, y, bond=0.61, letters=(3,))
    elif k == 7:                                                             # two electrons are gone
        sent(c, x, y, 3, True)
    else:                                                                    # a sign is gone
        sent(c, x, y, 4, False)


@figure("o1-04-eight-arrows-to-refuse", size=(FULL, H), aspect="auto", kind="mechanism", 
        alt="Eight drawings with a fault, in two rows. 1: ammonia and an oxonium ion, and a red arrow from a proton to nitrogen. 2: a "
            "chloride ion and a carbon atom with a plus sign, and a red arrow from carbon to chloride. 3: a tertiary chloride, and a "
            "red arrow from the line C-Cl into the empty paper. 4: ethene and a proton, and a red arrow from the empty paper to the "
            "proton. 5: an ammonium ion with four lines at nitrogen and a water molecule, and a red arrow from oxygen to nitrogen. 6: "
            "a hydroxide ion and chloromethane with an arrow from oxygen to carbon and no second arrow. 7: hydroxide and "
            "chloromethane give methanol and chlorine with three pairs and a minus sign. 8: the same step, and chlorine has four "
            "pairs and no sign.")
def eight(c):
    page(c, FULL, H)
    for k in range(8):
        x, y = (k % 4 + 0.5) * WIDE, 3.75 - 2.6 * (k // 4)
        one(c, k + 1, x, y)
        words(c, x - WIDE / 2 + 0.25, y + 1.15, str(k + 1), "accent")
        if k % 4:
            c.segment((x - WIDE / 2, y - 1.15), (x - WIDE / 2, y + 1.3), color="light", width=0.6)
    c.segment((0.15, 2.5), (13.3, 2.5), color="light", width=0.6)
