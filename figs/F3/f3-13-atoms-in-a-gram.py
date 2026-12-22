"""F3, Chapter 13, fig:con-atoms-in-a-gram. What limits the number of atoms in one gram of copper."""

from _f3_13 import DOUBT, READ, tint
from _f3_13c import COPPER, TOTAL_CU

from chb.figlib import FULL, figure


@figure("f3-13-atoms-in-a-gram", size=(FULL, 1.6), kind="graph",
        alt="Four bars in parts in a million. The number of atoms in a mole: 0. The molar mass of copper: 27. The balance with 0.1 milligram: 100. Together: 104.")
def atoms_in_a_gram(c):
    x0, u = 5.3, 0.062
    for i, (name, value) in enumerate([*COPPER.items(), ("together", TOTAL_CU)]):
        y, colour = 3.6 - 0.68 * i, DOUBT if name == "together" else READ
        c.text((0, y), name, pos="right", gap=0)
        if value:
            c.polygon([(x0, y - 0.21), (x0 + u * value, y - 0.21), (x0 + u * value, y + 0.21), (x0, y + 0.21)], fill=tint(colour, 0.35), color=colour, width=0.8)
        c.text((x0 + u * value + 0.15, y), f"{value:.0f}", pos="right", gap=0)
    c.segment((x0, 1.25), (x0, 3.9), width=0.8)
    c.text((0, 0.75), "Relative uncertainties in parts in a million.", pos="right", gap=0)
