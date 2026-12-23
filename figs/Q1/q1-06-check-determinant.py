"""Q1, Chapter 6, fig:spi-check-determinant. For the check: A and C are zero, B has the value -1 and D the value 6."""

from _q1_06 import FULL, INK, np, page, table, text

from chb.figlib import figure

H = 1.75
A = ((1, 4, 2), (3, 0, 5), (1, 4, 2))
B = ((1, 0, 2), (0, 1, 1), (1, 1, 2))
C = ((3, 2, 3), (1, 5, 1), (4, 0, 4))
D = ((1, 0, 0), (4, 2, 0), (5, 7, 3))
assert [round(float(np.linalg.det(np.array(m)))) for m in (A, B, C, D)] == [0, -1, 0, 6]


@figure("q1-06-check-determinant", size=(FULL, H), kind="drawing",
        alt="Four tables. A has the rows 1 4 2, 3 0 5, 1 4 2. B has the rows 1 0 2, 0 1 1, 1 1 2. C has the rows 3 2 3, 1 5 1, 4 0 4. D has the rows 1 0 0, 4 2 0, 5 7 3.")
def four(c):
    page(c, FULL, H)
    for i, (n, m) in enumerate(zip("ABCD", (A, B, C, D))):
        x = 1.75 + 3.35 * i
        table(c, x, 1.75, m)
        text(c, x, 3.55, n, INK, size="normalsize")
