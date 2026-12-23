"""E1, Chapter 3, fig:tee-exr-box. A corner of the crystal with three hydrogen ions in the water, before anything happens."""

from _e1 import page
from _e1_03 import STRUT, WATER, block, ion

from chb.figlib import FULL, figure


@figure("e1-03-problem-acid-box", size=(FULL, 1.9), kind="particles",
        alt="The edge of a crystal at the bottom of a box of water. From left to right: calcium, hydroxide, calcium, phosphate. Three hydrogen ions are in the water above. "
            "Beside it is an empty box with the words: a moment later.")
def box(c):
    page(c, FULL, 1.9)
    for x, t in ((0.3, "now"), (6.95, "a moment later: yours")):
        c.text((x + 0.05, 4.5), STRUT + t, pos="right", gap=0)
        block(c, x, 0.3, x + 6.2, 4.15, "", WATER, 0.88 if x < 1 else 0.96)
    for i, kind in enumerate(("Ca", "OH", "Ca", "PO4")):
        ion(c, (1.6 + 1.2 * i, 0.9), kind, r=0.45)
    for p in ((1.9, 3.1), (3.6, 2.6), (5.1, 3.3)):
        ion(c, p, "H")
