"""A2, Chapter 13, fig:wrg-check-clue. Four clues and what each of the two suspects says to them."""

from _a2_13 import A, B, FULL, cells, figure, page


@figure("a2-13-check-which-clue", size=(FULL, 1.75), aspect="auto", kind="story",
        alt="A table with four clues in rows and three columns: measured, structure of 2002, structure of today. Exact mass: "
            "416.1867, 416.1835, 416.1835. Rings and double bonds: 10, 10, 10. Kinds of carbon atoms: 5 CH3, 12 CH, 6 C in all "
            "three. Computed carbon lines: mean miss 6.8 ppm for the first structure and 1.8 ppm for the second.")
def check_which_clue(c):
    page(c, FULL, 1.75)
    cells(c, 0.05, 4.35, (4.6, 2.9, 2.9, 2.9), 0.85, [
        ["", "from the bottle", "structure of 2002", "structure of today"],
        ["(a) the exact mass", "416.1867", "416.1835", "416.1835"],
        ["(b) rings and double bonds", "10", "10", "10"],
        [r"(c) CH$_3$, CH, C", "5, 12, 6", "5, 12, 6", "5, 12, 6"],
        ["(d) the carbon lines", "23 lines", "miss by 6.8 ppm", "miss by 1.8 ppm"]], colours={(0, 2): B, (0, 3): A})
