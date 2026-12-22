"""P1, Chapter 8, fig:pul-problem-two-electrons. The root of the first price in units of 13.606 eV for ions with two electrons,
against the number of protons. H-: electron affinity; the others: NIST Atomic Spectra Database, version 5.12."""

import math

from _p1_08 import LEFT, RYDBERG

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

PRICE = {1: 0.754, 2: 24.587389, 3: 75.6401, 4: 153.896}              # eV, for two electrons and Z protons
ROOT = {z: math.sqrt(e / RYDBERG) for z, e in PRICE.items()}
assert [f"{r:.2f}" for r in ROOT.values()] == ["0.24", "1.34", "2.36", "3.36"]
NAME = {1: r"\mathrm{H^-}", 2: r"\mathrm{He}", 3: r"\mathrm{Li^+}", 4: r"\mathrm{Be^{2+}}"}


@figure("p1-08-problem-two-electrons", size=(WIDE, 2.9), kind="graph",
        alt="Four points for the hydride ion, helium, the lithium ion and the beryllium ion, each with two electrons. To the "
            "right the number of protons from 0 to 6, upwards the root of the price divided by 13.6 electronvolts: 0.24, 1.34, "
            "2.36 and 3.36. The points lie on a line that climbs by one for each proton. The place above 5 is empty.")
def two_electrons(c):
    f = ph.Frame(c, (0, 6.2), (0, 5.4), box=(0, 0, 7.4, 4.9))
    f.axes(r"Z", r"\sqrt{E/13.606\ \mathrm{eV}}", "", "", xticks=range(7), yticks=range(6), grid=True)
    for z, r in ROOT.items():
        c.point(f(z, r), color=LEFT, r=2.8)
        c.label(f(z, r), NAME[z], pos="below right" if z > 1 else "above", gap=4, color=LEFT)
    c.text(f(5, 4.4), "?", pos="center", size="large")
