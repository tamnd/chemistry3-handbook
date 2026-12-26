"""P7, Chapter 7, fig:btv-labelled-silver. A thought experiment: marked atoms in the metal, and where they are later."""

from _p7 import STRUT, liquid, page
from _p7_07 import atom, crystal, silver_ion

from chb.figlib import FULL, figure

COLOURS = "real"
COLUMNS, ROWS, R = 4, 7, 0.26
GONE = ((3, 1), (3, 3), (3, 4), (3, 6))                         # places at the surface that hold a plain atom later
PLACES = ((3.6, 1.55), (4.6, 2.3), (3.3, 3.1), (4.9, 3.7), (3.9, 4.35), (5.2, 1.5), (5.4, 4.6), (4.3, 3.2))
LATER = (1, 2, 4, 5)                                            # places in the water that hold a marked ion later
assert len(GONE) == len(LATER)


@figure("p7-07-labelled-silver", size=(FULL, 2.7), kind="particles",
        alt="Two pictures of silver in water with silver ions. Before: all 28 atoms of the metal are marked and none of the 8 ions. Later: four places "
            "at the surface of the metal hold plain atoms, and four of the eight ions are marked. The number of atoms and the number of ions are "
            "the same.")
def labelled(c):
    page(c, FULL, 2.7)
    every = {(i, k) for i in range(COLUMNS) for k in range(ROWS)}
    for x0, marked, dark, name in ((0.2, every, (), "before"), (7.1, every - set(GONE), LATER, "later")):
        liquid(c, x0 + 2.42, 1.1, x0 + 6.0, 5.2)
        crystal(c, x0 + 0.5, 1.4, COLUMNS, ROWS, R, marked)
        for n, (x, y) in enumerate(PLACES):
            silver_ion(c, x0 + x, y, R, n in dark)
        c.text((x0 + 3.0, 5.75), STRUT + r"\textbf{" + name + "}", pos="center")
    atom(c, 1.3, 0.45, 0.2, True)
    silver_ion(c, 1.85, 0.45, 0.2, True)
    c.text((2.15, 0.45), STRUT + "marked atom and ion", pos="right", gap=2)
    atom(c, 7.8, 0.45, 0.2)
    silver_ion(c, 8.35, 0.45, 0.2)
    c.text((8.65, 0.45), STRUT + "plain atom and ion", pos="right", gap=2)
    c.arrow((6.35, 3.2), (7.3, 3.2), width=1.2)
