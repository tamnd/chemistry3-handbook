"""Q1, Chapter 6, fig:spi-rows-and-columns. An exchange of rows changes the sign; equal rows and equal columns give zero."""

from _q1_06 import BACK, FULL, INK, KINETIC, SQUARE, np, page, table, text

from chb.figlib import figure

H = 2.45
A = ((2, 1, 0), (1, 3, 1), (0, 1, 2))
B = ((1, 3, 1), (2, 1, 0), (0, 1, 2))
C = ((2, 1, 0), (2, 1, 0), (0, 1, 2))
D = ((2, 2, 0), (1, 1, 1), (0, 0, 2))
assert [round(float(np.linalg.det(np.array(m)))) for m in (A, B, C, D)] == [8, -8, 0, 0]


@figure("q1-06-rows-and-columns", size=(FULL, H), kind="drawing",
        alt="Four tables of three rows. The first has the value 8. In the second the first two rows are exchanged, and the value is minus 8. In the third two rows are equal, and the value is 0: equal spins at the same place. "
            "In the fourth two columns are equal, and the value is 0: two electrons in one state.")
def rules(c):
    page(c, FULL, H)
    y = 4.0
    for x, m, value, rows, cols, w1, w2 in (
            (1.6, A, "$8$", (), (), "a table", ""),
            (4.75, B, "$-8$", (0, 1), (), "two rows exchanged:", "two electrons exchanged"),
            (8.35, C, "$0$", (0, 1), (), "two equal rows:", "same place, equal spin"),
            (11.75, D, "$0$", (), (0, 1), "two equal columns:", "the same state")):
        table(c, x, y, m, rows=rows, cols=cols)
        text(c, x, 2.25, value, KINETIC if value == "$0$" else SQUARE, size="large")
        text(c, x, 1.3, w1, INK)
        text(c, x, 0.8, w2, INK)
