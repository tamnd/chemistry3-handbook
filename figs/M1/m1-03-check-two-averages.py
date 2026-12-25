"""M1, Chapter 3, fig:avg-check-two-averages. A table with empty fields for four chains."""

from _m1_03 import FULL, MASS, NUM, bold, figure, frame, page, straight, table

CHAINS = [10, 10, 10, 50]                               # kg/mol, one bead for each 10


@figure("m1-03-check-two-averages", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="A table with four rows for chains of 10, 10, 10 and 50 kilograms per mole, each drawn with one bead for each 10. The column of the masses is filled, and the column of the squares and both sums are empty.")
def check(c):
    page(c, FULL, 2.1)
    rows = [[bold("chain"), bold("drawn"), bold("its molar mass, kg/mol"), bold("its square")]]
    rows += [[str(k + 1), "", str(m), ""] for k, m in enumerate(CHAINS)] + [["sum", "", "", ""]]
    mids = table(c, 0.4, 5.15, (1.6, 3.8, 4.2, 3.0), rows, h=0.78, align="lccc", inks=("ink", "ink", NUM, MASS))
    for y, m in zip(mids[1:5], CHAINS, strict=True):
        straight(c, 2.35, y, m // 10, 0.55, 0.19, NUM, 0.55)
        frame(c, 10.6, y - 0.26, 12.4, y + 0.26, MASS, "white", 0.9, "dashed")
    frame(c, 7.0, mids[5] - 0.26, 8.8, mids[5] + 0.26, NUM, "white", 0.9, "dashed")
    frame(c, 10.6, mids[5] - 0.26, 12.4, mids[5] + 0.26, MASS, "white", 0.9, "dashed")
