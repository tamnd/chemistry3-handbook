"""S13, Chapter 2, fig:foi-layers. A cut through the gold foil: rows of atoms with a gap for the ones that are left out."""

from _s13 import page
from _s13_02 import GOLD, PROTON, alpha

from chb.figlib import WIDE, figure, tint


@figure("s13-02-gold-foil-layers", size=(WIDE, 1.6), kind="particles",
        alt="A cut through the foil. Gold atoms stand in columns side by side, first six columns, then a gap with three dots, "
            "then six columns. A bracket over all of them says 1560 atoms, 0.0004 mm. An alpha particle flies in from the left.")
def gold_foil_layers(c):
    page(c, WIDE, 1.6)
    r = 0.27
    for x0 in (2.6, 7.0):
        for i in range(6):
            for j in range(5):
                c.circle((x0 + 2 * r * i, 0.55 + 2 * r * j), r, fill=tint(GOLD, 0.55), color=GOLD, width=0.6)
    for k in (-1, 0, 1):
        c.circle((6.15 + 0.28 * k, 1.63), 0.05, fill="ink", color=None)
    x1, x2 = 2.6 - r, 7.0 + 11 * r
    c.brace((x1, 3.05), (x2, 3.05), "1560 atoms, 0.0004 mm", math=False)
    alpha(c, 0.5, 1.63, 0.13)
    c.arrow((0.72, 1.63), (2.2, 1.63), color=PROTON, width=1.2)
