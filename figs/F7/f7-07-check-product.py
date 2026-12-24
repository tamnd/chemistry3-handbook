"""F7, Chapter 7, fig:apt-check-product. For the check: the row A2 times the row E, with empty boxes."""

from _f7_07 import DARK, PAPER, ROWS, page, row, square, three

from chb.figlib import WIDE, figure


@figure("f7-07-check-product", size=(WIDE, 1.9), kind="drawing",
        alt="The row A2, 1, 1, minus 1, and under it the row E, 2, minus 1, 0, for the classes E, two C3 and three sigma v. Under the line are three empty boxes.")
def boxes(c):
    page(c, WIDE, 1.9)
    x, cell = 3.7, (1.4, 0.78)
    three(c, x, 3.95, ROWS["C3v"]["A2"], cell=cell, side=row("A2"), size="large")
    three(c, x, 3.17, ROWS["C3v"]["E"], heads=False, cell=cell, side=r"\times\;" + row("E"), size="large")
    c.segment((x - 1.5, 2.25), (x + 4.3, 2.25), width=0.9)
    for k in range(3):
        a = x + 1.4 * k + 0.2
        square(c, (a, 0.85), (a + 1.0, 1.85), color=DARK, fill=PAPER, width=1.1)
