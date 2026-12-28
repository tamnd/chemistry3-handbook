"""Q2, Chapter 12, fig:err-problem-two. Ten errors of two invented methods."""
from _q2_12 import FULL, STRUT, figure, mae, me, np, num, page, table


@figure("q2-12-problem-two-methods", size=(FULL, 1.5), kind="drawing",
        alt="A table with the errors of two methods for ten reactions, in kJ/mol. A: 3, minus 4, 5, minus 2, 1, minus 5, 4, minus 3, 2, minus 1. B: 6, 7, 6, 5, 6, 7, 6, 5, 6, 6.")
def chart(c):
    page(c, FULL, 1.5)
    a, b = (3, -4, 5, -2, 1, -5, 4, -3, 2, -1), (6, 7, 6, 5, 6, 7, 6, 5, 6, 6)
    assert me(a) == 0 and mae(a) == 3 and me(b) == 6 and abs(mae(np.array(b) - 6) - 0.4) < 1e-9
    body = [["reaction", *(str(i + 1) for i in range(10))], ["method A", *(num(v, 0, True) for v in a)], ["method B", *(num(v, 0, True) for v in b)]]
    table(c, 0.1, 3.5, (2.7, *([1.05] * 10)), body, h=1.05, lines_at=(2,))
