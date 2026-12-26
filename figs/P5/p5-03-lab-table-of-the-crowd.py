"""P5, Chapter 3, fig:rgd-lab-table. The table of the paper lab: fourteen rows, and the first two are filled in."""

from _p5 import STRUT
from _p5_03 import FULL, figure, math, page, says

from chb.figlib.table import Table

H = 3.55
S = 0.02766
HEAD = ["$J$", "$2J+1$", "$J(J+1)$", STRUT + "factor", STRUT + "crowd", STRUT + "percent"]


@figure("p5-03-lab-table-of-the-crowd", size=(FULL, H), kind="drawing",
        alt="A table with the columns J, 2J+1, J(J+1), factor, crowd and percent, and with fourteen rows for J = 0 to 13. The rows for 0 and 1 are filled in: 1, 0, 1.000, 1.000 and 2.8 percent, and 3, 2, 0.946, 2.839 and 7.8 percent. All others are empty.")
def draw(c):
    page(c, FULL, H)
    total = sum((2 * j + 1) * math.exp(-S * j * (j + 1)) for j in range(14))
    rows = []
    for j in range(14):
        e = math.exp(-S * j * (j + 1))
        rows.append([str(j), str(2 * j + 1), str(j * (j + 1)), f"{e:.3f}", f"{(2 * j + 1) * e:.3f}", f"{100 * (2 * j + 1) * e / total:.1f}"] if j < 2 else [str(j)] + [""] * 5)
    assert rows[1][4:] == ["2.839", "7.8"], rows[1]
    Table(c, rows, head=HEAD, widths=[1.2, 2.0, 2.2, 2.4, 2.4, 2.2], height=0.53, at=(0.5, 8.75))
    for k in range(1, 14):
        c.segment((0.5, 8.22 - 0.53 * k), (12.9, 8.22 - 0.53 * k), color="light", width=0.6)
    says(c, 13.0, 0.35, "calculated: two rows. The others are yours.")
