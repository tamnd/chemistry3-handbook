"""T4, Chapter 1, problem. Five invented costs on paper with equal factors."""

from _t4_01 import FULL, MASS, comma, dot, figure, page, plot, says

H = 2.75
POINTS = [(1, 500), (10, 260), (100, 118), (1000, 64), (10000, 31)]


@figure("t4-01-problem-log-paper", size=(FULL, H), kind="graph", aspect="auto",
        alt="Five open rings on paper with equal factors: cost 500 at 1 unit, 260 at 10, 118 at 100, 64 at 1000 and 31 at 10,000. They lie near a falling straight line that is not drawn.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.6, 12.6, 6.0), (0.7, 200000), (10, 700), (1, 10, 100, 1000, 10000, 100000), (10, 20, 50, 100, 200, 500), "units made so far", "cost of one unit", grid=True, factors=True, tick=comma)
    for n, v in POINTS:
        dot(c, *at(n, v), "invented", MASS, 3.0)
    says(c, 13.2, 0.3, "invented numbers")
