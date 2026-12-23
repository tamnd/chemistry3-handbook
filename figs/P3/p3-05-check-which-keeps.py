"""P3, Chapter 5, fig:low-check-keeps. Four crystals: which one keeps a rest?"""

import math

from _p3_05 import CARBON, CHLORINE, NITROGEN, OXYGEN, PROTON, STEEL, ball, page, rod, words

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p3-05-check-which-keeps", size=(FULL, 1.75), aspect="auto", kind="particles",
        alt="Four small layers of nine particles: single atoms of argon, rods of carbon dioxide with a carbon atom in the middle and equal ends, rods of laughing gas with two nitrogen atoms and one oxygen atom, and pairs of "
            "hydrogen and chlorine.")
def four(c):
    page(c, FULL, 1.75)
    for k, name in enumerate(("argon", "carbon dioxide", "laughing gas", "hydrogen chloride")):
        x0 = 1.75 + 3.32 * k
        for j in range(3):
            for i in range(3):
                p = (x0 + 0.92 * (i - 1), 2.55 + 0.85 * (j - 1))
                a = math.radians(35 if j % 2 else -35)
                if k == 0:
                    ball(c, *p, 0.32, STEEL)
                elif k == 1:
                    rod(c, *p, a, (OXYGEN, OXYGEN), 0.16, 0.48, middle=CARBON)
                elif k == 2:
                    rod(c, *p, a, (NITROGEN, OXYGEN), 0.16, 0.48, middle=NITROGEN)
                else:
                    rod(c, *p, a, (PROTON, CHLORINE), 0.18, 0.34)
        words(c, x0, 0.6, name)
