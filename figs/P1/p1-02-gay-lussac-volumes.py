"""P1, Chapter 2, fig:mol-gay-lussac-volumes. Two volumes of hydrogen and one of oxygen make two of water vapour."""

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

BEFORE, AFTER = {"H2": 12, "O2": 6}, {"H2O": 12}
ch.conserved(BEFORE, AFTER)
W, H = 3.6, 3.6


@figure("p1-02-gay-lussac-volumes", size=(FULL, 1.7), kind="particles",
        alt="Two boxes with six hydrogen molecules each and one box with six oxygen molecules, then an arrow, then two "
            "boxes with six water molecules each. The boxes are all of one size.")
def gay_lussac(c):
    x = 0.0
    for k, g in enumerate(("H2", "H2", "O2", "H2O", "H2O")):
        vessel = ch.box(c, x, 0, x + W, H)
        ch.fill(c, vessel, {g: 6}, r=0.32, seed=11 + k)
        if k in (0, 3):
            c.label((x + W + 0.1, -0.65), "2\\text{ volumes of }" + ch.tex(g), pos="center")
        if k == 2:
            c.label((x + W / 2, -0.65), "1\\text{ volume of }" + ch.tex(g), pos="center")
            c.arrow((x + W + 0.35, H / 2), (x + W + 1.65, H / 2), width=1.3)
        x += W + {0: 0.2, 1: 1.1, 2: 2.0, 3: 0.2, 4: 0}[k]
        if k == 1:
            c.label((x - 0.55, H / 2), "+", pos="center")
