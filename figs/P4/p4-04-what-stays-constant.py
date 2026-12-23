"""P4, Chapter 4, fig:ste-stays-constant. The table of hydrogen and bromine, and two sums of its rows."""

from _p4_04 import FORMED, FULL, HIDDEN, USED, np, page, sums, table

from chb.figlib import figure

ROWS = ((r"\mathrm{H_2}", (0, -1, 0, 1, 0)), (r"\mathrm{Br_2}", (-1, 0, -1, 0, 1)), (r"\mathrm{HBr}", (0, 1, 1, -1, 0)),
        (r"\mathrm{H}", (0, 1, -1, -1, 0)), (r"\mathrm{Br}", (2, -1, 1, 1, -2)))
assert sums(ROWS, (2, 0, 1, 1, 0)) == [0] * 5 and sums(ROWS, (0, 2, 1, 0, 1)) == [0] * 5
assert np.linalg.matrix_rank(np.array([r[1] for r in ROWS])) == 3
RATES = (r"k_1[\mathrm{Br_2}]", r"k_2[\mathrm{Br}][\mathrm{H_2}]", r"k_3[\mathrm{H}][\mathrm{Br_2}]", r"k_{-2}[\mathrm{H}][\mathrm{HBr}]", r"k_{-1}[\mathrm{Br}]^2")


@figure("p4-04-what-stays-constant", size=(FULL, 2.4), kind="mechanism",
        alt="The table with five steps and five substances. Under it two more rows. Two times H2 plus HBr plus H is zero in each column. Two times Br2 plus HBr plus Br is zero in "
            "each column too.")
def two_sums(c):
    page(c, FULL, 2.4)
    at = table(c, 0.1, 5.95, RATES, ROWS, first=2.9, cw=2.05, rh=0.62, colors={3: HIDDEN, 4: HIDDEN})
    for y, words, color in ((1.35, r"2\,\mathrm{H_2} + \mathrm{HBr} + \mathrm{H}", USED), (0.6, r"2\,\mathrm{Br_2} + \mathrm{HBr} + \mathrm{Br}", FORMED)):
        c.label((1.55, y), words, pos="center", color=color)
        for j in range(5):
            c.label((at(0, j)[0], y), "0", pos="center", color=color)
        c.rounded_rect(0.1, y - 0.3, 13.25, y + 0.3, 0.1, color=color, width=1.0)
