"""A1, Chapter 4, fig:spc-look-here. The skeleton of citric acid with the three protons that can leave, and the one that stays."""

import numpy as np
from _a1_04 import ANALYTE, GREY, STRUT, page, tint

from chb.figlib import FULL, figure, molecules

COLOURS = "real"
MOL = molecules.structure("structures/citric-acid.yaml")
assert MOL.formula == "C6H8O7"
BOND = 1.12
ACID, STAYS = (0, 8, 12), 5                    # the oxygen atoms of the three acid groups, and of the fourth OH


@figure("a1-04-look-here-first", size=(FULL, 2.45), aspect="auto", kind="structure",
        alt="The skeleton of citric acid. Three blue patches mark the OH of the three acid groups, each beside a double-bonded oxygen. The fourth OH, on the "
            "middle carbon atom, is in a dashed grey ring.")
def look(c):
    page(c, FULL, 2.45)
    xy = np.asarray(MOL.xy, float)
    middle = (xy.min(0) + xy.max(0)) / 2
    at = np.array([6.73, 3.1])

    def spot(i, dx=0.0, dy=0.0):
        return tuple(at + BOND * (xy[i] - middle) + (dx, dy))

    for i in ACID:
        side = -0.13 if i == 0 else 0.13
        c.circle(spot(i, side), 0.52, n=48, fill=tint(ANALYTE, 0.78), color=ANALYTE, width=0.9, layer=0)
    ring = [(spot(STAYS, 0.13)[0] + 0.5 * np.cos(t), spot(STAYS, 0.13)[1] + 0.5 * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 49)]
    c.path(ring, color=GREY, width=1.0, dash="dashed")
    molecules.skeletal(c, MOL, at=at - BOND * (middle - xy[0]), bond=BOND)
    for i, dx, pos in ((0, -0.75, "left"), (8, 0.75, "right"), (12, 0.75, "right")):
        c.text(spot(i, dx), STRUT + "can leave", pos=pos, color=ANALYTE)
    c.text(spot(STAYS, 0.13, 0.78), STRUT + "stays", color="mutedtext")
