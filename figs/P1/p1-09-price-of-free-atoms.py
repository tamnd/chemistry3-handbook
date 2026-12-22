"""P1, Chapter 9, fig:bon-price-of-free-atoms. What one mole of single atoms costs, from sodium, chlorine and copper."""

import math

from _p1_09 import CU_APART, ENERGY, MARK, STEPS, tint

from chb.figlib import FULL, figure
from chb.figlib import elements as el

COLOURS = "real"   # dark mode of the site keeps them
COST = (("Na", "sodium metal", STEPS["free the Na"], "107 kJ"), ("Cl", "chlorine gas", ENERGY["Cl2"] / 2, "121 kJ"),
        ("Cu", "copper metal", CU_APART, "338 kJ"))
assert [int(v) for _, _, v, _ in COST] == [107, 121, 338]
K = 1 / 80
R = 0.2


@figure("p1-09-price-of-free-atoms", size=(FULL, 2.2), kind="graph",
        alt="Three rows. Each has a small lump of atoms, one atom that leaves it, and a bar for the energy of one mole of "
            "such atoms. Sodium metal 107 kilojoules, chlorine gas with its pairs 121, copper metal 338.")
def price_of_free_atoms(c):
    for i, (s, words, v, number) in enumerate(COST):
        y = -1.3 * i
        c.text((-3.6, y), words, pos="left", gap=3)
        if s == "Cl":
            el.atom(c, (-2.62, y), s, r=R, show="none")
            el.atom(c, (-2.62 - 1.6 * R, y), s, r=R, show="none")
        else:
            for a in range(0, 360, 60):
                el.atom(c, (-2.8 + 2 * R * math.cos(math.radians(a)), y + 2 * R * math.sin(math.radians(a))), s, r=R, show="none")
            el.atom(c, (-2.8, y), s, r=R, show="none")
        c.arrow((-2.1, y), (-1.2, y), color="muted", width=1.0)
        el.atom(c, (-0.75, y), s, r=0.27, size="scriptsize")
        c.polygon([(0, y - 0.3), (v * K, y - 0.3), (v * K, y + 0.3), (0, y + 0.3)], fill=tint(MARK, 0.45), color=MARK, width=0.8)
        c.text((v * K, y), number, pos="right", gap=4)
    c.segment((0, -3.1), (0, 0.5), width=0.9)
