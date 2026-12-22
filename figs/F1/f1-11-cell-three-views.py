"""F1, Chapter 11, fig:cha-cell-three-views. A broth, one cell of it, and the mean with its spread."""

import math
import random

from _f1_11 import HEAVY, IONS, MARK
from _f1_11b import SIGMA, in_rod, rod

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

BROTH = "#C9A65A"


@figure("f1-11-cell-three-views", size=(FULL, 2.6), panels=3, kind="three-views",
        alt="Three panels. What you see: a tube with a cloudy yellow liquid. What the particles do: a cell with groups that hold a hydrogen ion and a few "
            "free ions, one group that lets an ion go and one that catches one. What the symbols say: a mean of 28.6, a spread of 5.3, and a pH "
            "of 7.5 for the mean.")
def cell_three_views(see, do, symbols):
    ch.three_views(see, do, symbols, height=10)
    see.path([(3.6, 9.4), (3.6, 2.2), (3.9, 1.35), (4.5, 0.85), (5.0, 0.75), (5.5, 0.85), (6.1, 1.35), (6.4, 2.2), (6.4, 9.4)], width=1.4)
    see.polygon([(3.68, 6.6), (3.68, 2.2), (3.97, 1.42), (4.53, 0.94), (5.0, 0.84), (5.47, 0.94), (6.03, 1.42), (6.32, 2.2), (6.32, 6.6)],
                fill=tint(BROTH, 0.45), color="none", width=0)
    see.text((6.7, 4.2), "cloudy", pos="right", gap=0)
    k = 3.5
    rod(do, 0.35, 4.2, k, MARK, tint(MARK, 0.88))
    rng = random.Random(8)
    for i, (u, v) in enumerate(in_rod(rng, 26, rim=0.12, apart=0.2)):
        p = (0.35 + k * u, 4.2 + k * v)
        if i < 16:                                                      # a group that holds its ion
            do.circle(p, 0.27, fill=tint(MARK, 0.35), color="none", width=0)
            do.circle((p[0] + 0.17, p[1] + 0.17), 0.11, fill=HEAVY, color="none", width=0)
        elif i < 19:                                                    # a group whose ion is free
            do.circle(p, 0.27, fill="white", color=MARK, width=1.0)
        elif i < 22:
            do.circle(p, 0.11, fill=HEAVY, color="none", width=0)
    do.circle((1.1, 2.9), 0.27, fill=tint(MARK, 0.35), color="none", width=0)
    do.circle((1.27, 3.07), 0.11, fill=HEAVY, color="none", width=0)
    do.text((1.7, 2.9), "holds an ion", pos="right", gap=0)
    do.circle((1.1, 1.9), 0.27, fill="white", color=MARK, width=1.0)
    do.text((1.7, 1.9), "its ion is free", pos="right", gap=0)
    do.circle((1.1, 0.95), 0.11, fill=HEAVY, color="none", width=0)
    do.text((1.7, 0.95), "free ion", pos="right", gap=0)
    assert f"{IONS:.1f} {SIGMA:.1f} {-math.log10(IONS / 6.02214076e23 / 1.5e-15):.2f}" == "28.6 5.3 7.50"
    symbols.label((5, 7.9), r"\bar k = 28.6", pos="center")
    symbols.label((5, 6.3), r"\sigma = \sqrt{28.6} = 5.3", pos="center")
    symbols.label((5, 4.2), r"\mathrm{pH} = -\log_{10}\frac{\bar k}{N_\mathrm{A}V\,\mathrm{mol/L}}", pos="center")
    symbols.label((5, 2.2), r"\mathrm{pH} = 7.5", pos="center")
