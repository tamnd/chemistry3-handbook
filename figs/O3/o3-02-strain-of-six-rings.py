"""O3, Chapter 2: strain of six rings."""

from _o3_02 import strain
from _o3_02_draw import FULL, page, axes, bar, GREY, LARGE_RING, SMALL_RING, words, figure


@figure("o3-02-strain-of-six-rings", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Two rows of bars for the rings from three to eight. Strain in all: 115.4, 109.4, 27.1, 1.1, 27.0 and 39.5 "
            "kilojoules per mole. For each group: 38.5, 27.4, 5.4, 0.2, 3.9 and 4.9.")
def strain_of_six_rings(c):
    page(c, FULL, 2.75)
    left = axes(c, (1.3, 6.4, 1.2, 6.0), (2.4, 8.6), (0, 125), [], [0, 25, 50, 75, 100, 125], "", "in all, kJ/mol")
    right = axes(c, (8.2, 13.3, 1.2, 6.0), (2.4, 8.6), (0, 41.67), [], [0, 10, 20, 30, 40], "", "for each group, kJ/mol")
    for at, part in ((left, False), (right, True)):
        words(c, at(5.5, 0)[0], 0.4, "number of $\\mathrm{CH_2}$ groups")
        for n in range(3, 9):
            v = strain(n) / (n if part else 1)
            (x0, y0), (x1, y1) = at(n - 0.33, 0), at(n + 0.33, v)
            bar(c, x0, x1, y0, y1, SMALL_RING if n in (3, 4) else LARGE_RING if n in (5, 8) else GREY, f"{v:.1f}")
            words(c, (x0 + x1) / 2, 0.95, str(n), "mutedtext")
