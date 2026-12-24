"""F7, Chapter 5, fig:mtx-water-four. The four moves of water: the element on the molecule, and the matrix under it."""

from _f7 import MIRROR, TURN, page
from _f7_05 import WATER, WATER_TEX, colour, mark, matrix, square, tint, water

from chb.figlib import FULL, figure


@figure("f7-05-moves-of-water-as-matrices", size=(FULL, 2.7), kind="drawing",
        alt="Four columns, each with a molecule of water above and a square of nine numbers below. E has 1, 1, 1 on the diagonal. C 2 with an upright blue axis has minus 1, minus 1, 1. Sigma x z, an orange line across the molecule, has 1, minus 1, 1. Sigma y z, an orange frame round the molecule, has minus 1, 1, 1. All other numbers are zero.")
def four(c):
    page(c, FULL, 2.7)
    for k, (name, m) in enumerate(WATER.items()):
        x = 1.75 + 3.33 * k
        if name == "sy":
            square(c, (x - 1.25, 3.55), (x + 1.25, 5.35), color=MIRROR, fill=tint(MIRROR, 0.9), width=1.1, dash="dashed")
        if name in ("C2", "sx"):
            c.segment((x, 3.3), (x, 5.6), color=TURN if name == "C2" else MIRROR, width=1.4, dash="solid" if name == "C2" else "dashed")
        if name == "C2":
            mark(c, (x, 5.75), 2)
        water(c, (x, 4.45), 1.0, 0.25)
        c.label((x, 6.35), WATER_TEX[name], pos="center", color=colour(name))
        matrix(c, (x, 1.45), m, cell=(0.7, 0.56), heads=("x", "y", "z"))
        assert all(abs(m[i, j]) < 1e-9 for i in range(3) for j in range(3) if i != j)
