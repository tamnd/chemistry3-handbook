"""A3, Chapter 10: twin with heavy atoms."""

from _a3_10 import ANALYTE, WRONG, page, words
from chb.figlib import FULL, figure, molecules


@figure("a3-10-twin-with-heavy-atoms", size=(FULL, 2.6), aspect="auto", kind="structure",
        alt="Two skeletal formulas of caffeine side by side. In the right one the carbon atoms of the three methyl groups are "
            "marked with 13. Below stand 195.0877 and 198.0977.")
def twin_with_heavy_atoms(c):
    page(c, FULL, 2.6)
    for x, twin in ((3.7, False), (10.4, True)):
        mol = molecules.structure("structures/caffeine.yaml")
        d = molecules.skeletal(c, mol, at=(x + 1.7, 2.35), bond=0.95, highlight=(1, 10, 14) if twin else ())
        if twin:
            for i, (dx, dy, pos) in ((0, (0.12, -0.3, "center")), (9, (-0.1, -0.35, "center")), (13, (-0.25, 0.28, "center"))):
                words(c, d.at[i][0] + dx, d.at[i][1] + dy, r"$^{13}\mathrm{C}$", WRONG, pos)
        words(c, x, 0.95, "the twin" if twin else "caffeine")
        words(c, x, 0.45, "198.0977" if twin else "195.0877", ANALYTE)
