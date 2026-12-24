"""P7, Chapter 14, fig:abs-single-ion-is-an-assumption. A sum that is measured and a split that is not."""

import math

from _p7 import page
from _p7_ideas import box, link
from _p7_14 import CLUSTER, EV, HIGH, R, SKIN, T
from _p7_06 import table

from chb.figlib import FULL, figure

CHLORIDE = 25.262 * 4.184 - 3.613 * EV + R * T * math.log(4) / 1000       # Cl(g) of NBS 270, electron affinity of P1 Chapter 8, four ways of the atom
BOTH = table("Cl-(aq)", "dfG") - HIGH - CHLORIDE
assert [round(v, 1) for v in (CHLORIDE, BOTH, BOTH - CLUSTER, BOTH - SKIN)] == [-239.5, -1408.8, -304.3, -320.5]


@figure("p7-14-single-ion-is-an-assumption", size=(FULL, 2.7), kind="map",
        alt="A map. Both ions together gain 1408.8 kilojoules in water, and this is measured. From there an arrow goes to a rule for the split, which is assumed. Two rules give two pairs: -1104.5 and -304.3, or -1088.4 and -320.4.")
def split(c):
    page(c, FULL, 2.7)
    a = box(c, 2.3, 3.4, 4.0, 1.75, [r"$\mathrm{H^+}$ and $\mathrm{Cl^-}$ together", "−1408.8 kJ/mol", "measured"], strong=True)
    b = box(c, 6.9, 3.4, 2.9, 1.75, ["a rule for the", "two shares:", "assumed"], colour="#B45309")
    d = box(c, 11.4, 5.3, 3.5, 1.75, ["with one rule:", r"$\mathrm{H^+}$: −1104.5", r"$\mathrm{Cl^-}$: −304.3"])
    e = box(c, 11.4, 1.5, 3.5, 1.75, ["with another rule:", r"$\mathrm{H^+}$: −1088.4", r"$\mathrm{Cl^-}$: −320.4"])
    link(c, a, b)
    link(c, b, d)
    link(c, b, e)
