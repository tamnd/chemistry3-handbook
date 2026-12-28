"""Q2, Chapter 10, fig:irn-check-factor. Six computed waves and six bands of the liquid, methanol without its name."""

from _q2_10 import FULL, HYBRID, grid_table, lines, page

from chb.figlib import figure


BANDS = (3328, 2834, 1450, 1115, 1030, 655)


@figure("q2-10-check-factor-from-six", size=(FULL, 1.75), kind="drawing",
        alt="A table with two rows and six columns: six computed waves from the highest to the lowest, and below them the six measured bands 3328, 2834, 1450, "
            "1115, 1030 and 655.")
def fig(c):
    page(c, FULL, 1.75)
    w = [v for v, _ in lines("methanol")]
    pick = [w[11], w[8], w[5], w[3], w[1], w[0]]
    grid_table(c, [["computed", *(f"{v:.0f}" for v in pick)], ["measured", *map(str, BANDS)]], ["cm$^{-1}$", *"123456"], [2.8] + [1.7] * 6, (0.4, 3.6),
               height=0.95, color=HYBRID)
