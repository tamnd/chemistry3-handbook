"""P4, Chapter 1, fig:rat-pairs-count-as-one. The same 24 nitrogen atoms: single NO2 only, and 12 single with 6 pairs."""

from _p4_01 import FULL, page

from chb.figlib import figure
from chb.figlib import particles as pt

R = 0.155
D = 0.95
PAIRS = {"N2O4": [("N", -0.52, 0.0), ("N", 0.52, 0.0), *[("O", s * (0.52 + 0.45), t * 0.78) for s in (-1, 1) for t in (-1, 1)]]}
LEFT, RIGHT = {"NO2": 24}, {"NO2": 12, "N2O4": 6}


@figure("p4-01-pairs-count-as-one", size=(FULL, 2.35), kind="particles",
        alt="Two boxes of the same size. The left box has 24 single molecules of NO2. The right box has 12 single molecules of "
            "NO2 and 6 pairs, N2O4. Both have 24 nitrogen atoms, and the walls of the right box feel 18 molecules.")
def pairs(c):
    page(c, FULL, 2.35)
    pt.conserved(LEFT, RIGHT)
    for x0, contents, seed, words in ((0.05, LEFT, 5, "24 molecules"), (6.95, RIGHT, 8, "12 + 6 = 18 molecules")):
        v = pt.box(c, x0, 1.2, x0 + 6.4, 5.85)
        pt.fill(c, v, contents, r=R, seed=seed, shapes=PAIRS, gap=0.1)
        c.text((x0 + 3.2, 0.8), words, pos="center")
        c.text((x0 + 3.2, 0.3), "24 nitrogen atoms", pos="center", color="muted")
