"""T4, Chapter 1, Section 5. A learning curve with r = 0.8 on two kinds of paper."""

from _t4_01 import FULL, LINE, MASS, comma, cost, figure, mark, page, plot, says, words

H = 2.95
N = [2 ** k for k in range(8)]
assert [round(cost(n), 1) for n in N[:4]] == [100.0, 80.0, 64.0, 51.2]


@figure("t4-01-learning-curve", size=(FULL, H), kind="graph", aspect="auto",
        alt="Two graphs of the cost of a unit against the number of units made so far, for a learning ratio of 0.8. On the left with equal steps the curve falls steeply and then slowly. On the right with equal factors it is a straight line. Squares mark the units 1, 2, 4, 8, 16, 32, 64 and 128 with the costs 100, 80, 64, 51, 41, 33, 26 and 21.")
def way(c):
    page(c, FULL, H)
    a = plot(c, (1.05, 1.6, 6.1, 6.2), (0, 130), (0, 100), (0, 32, 64, 96, 128), (0, 20, 40, 60, 80, 100), "units made so far", "cost of one unit", grid=True)
    b = plot(c, (8.0, 1.6, 13.0, 6.2), (1, 200), (10, 100), (1, 10, 100), (10, 20, 50, 100), "units made so far", "cost of one unit", grid=True, factors=True)
    c.path([a(1 + 129 * (k / 150) ** 2, cost(1 + 129 * (k / 150) ** 2)) for k in range(151)], color=MASS, width=1.8)
    c.segment(b(1, cost(1)), b(180, cost(180)), color=MASS, width=1.8)
    for n in N:
        mark(c, *a(n, cost(n)), MASS)
        mark(c, *b(n, cost(n)), MASS)
    words(c, 4.0, 5.75, "equal steps", colour=LINE)
    words(c, 11.7, 5.75, "equal factors", colour=LINE)
    says(c, 13.2, 0.3, r"model: each doubling leaves 80 percent")
