"""Q1, Chapter 4, fig:vib-turn-the-ball. The real functions on a ball for J = 1, 2, 3 and M from 0 to J."""

from _q1_04 import FULL, INK, globe, page, text

from chb.figlib import figure

H = 3.6
VIEW = (-60, 22)


@figure("q1-04-turn-the-ball", size=(FULL, H), kind="orbital",
        alt="Nine balls in three rows. Row J = 1: one with a blue upper half and an orange lower half, and one with the halves side by side. Row J = 2: blue poles with an orange belt, four patches, and four strips from pole to "
            "pole. Row J = 3: four belts, and then patches and six strips.")
def balls(c):
    page(c, FULL, H)
    for m in range(4):
        text(c, 3.0 + 2.85 * m, 8.75, f"$M = {m}$", INK)
    for j in (1, 2, 3):
        y = 7.2 - 2.75 * (j - 1)
        text(c, 0.85, y, f"$J = {j}$", INK)
        for m in range(j + 1):
            globe(c, (3.0 + 2.85 * m, y), 1.22, j, m, view=VIEW, step=6)
