"""I2, Chapter 8, fig:mlo-six-shifts. The square of the fit for each of six ligands and five clouds, and the sums."""

from _i2_04 import TEX
from _i2_08 import FIVE, SIX, page, shift
from chb.figlib import FULL, figure
from chb.figlib.table import Table

WORD = {0.0: "0", 0.25: r"$\frac{1}{4}$", 0.75: r"$\frac{3}{4}$", 1.0: "1", 3.0: "3", 4.0: "4"}


@figure("i2-08-add-six-shifts", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="A table with the five d clouds as columns. Along the bond: each of the two ligands on z gives 1 to z squared and nothing else; each of the two on x and the two on y gives one quarter to z squared and three quarters "
            "to x squared minus y squared; sums 3, 3, 0, 0, 0. Beside the bond: a ligand on z gives 1 to x z and 1 to y z, one on x gives 1 to x y and 1 to x z, one on y gives 1 to x y and 1 to y z; sums 0, 0, 4, 4, 4.")
def add_six_shifts(c):
    page(c, FULL, 3.1)
    one = {"z": (0, 0, 1), "x": (1, 0, 0), "y": (0, 1, 0)}
    rows = [["", *(rf"$\mathrm{{d}}_{{{TEX[n]}}}$" for n in FIVE)]]
    for kind, word in ((0, "along"), (1, "beside")):
        for axis, p in one.items():
            rows.append([f"{word}, each of two on ${axis}$", *(WORD[round(shift(n, [p])[kind], 6)] for n in FIVE)])
        rows.append([r"\textbf{sum of six, in $e_\sigma$}" if kind == 0 else r"\textbf{sum of six, in $e_\pi$}", *(r"\textbf{" + WORD[round(shift(n, SIX)[kind], 6)] + "}" for n in FIVE)])
    Table(c, [[r"\strut " + w for w in r] for r in rows], height=0.82, widths=[4.6, *([1.65] * 5)], at=(0.25, 7.65), align=["left", *(["center"] * 5)])
