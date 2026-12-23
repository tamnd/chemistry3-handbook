"""S15, Chapter 7, fig:run-wrong-after-box. Two drawings of the box after the reaction, one without the rest."""

from _s15 import STRUT, page
from _s15_06 import cross, group, mol, tick

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("s15-07-wrong-after-box", size=(FULL, 2.2), kind="drawing",
        alt="Two boxes. The left box has six molecules of water and nothing else, and 6 atoms of O. It has the sign for wrong. The right box has six molecules of water and one O2, and 8 atoms of O. It has the sign for right.")
def f(c):
    page(c, FULL, 2.2)
    for x, whole in ((0.3, False), (7.1, True)):
        ch.box(c, x, 1.7, x + 6.0, 5.2)
        group(c, x + (3.0 if not whole else 2.4), 3.45, "H2O", 6, 0.3, 3, 0.25, 1.3)
        if whole:
            mol(c, x + 5.15, 3.45, "O2", 0.3, 90)
        c.text((x + 2.9, 1.2), STRUT + ("6 atoms of O, and 8 before" if not whole else "8 atoms of O, and 8 before"))
        (tick if whole else cross)(c, x + 3.0, 0.55, 0.2)
