"""T6, Chapter 7, section 2, check question. A curve F(t) to read."""

from _t6 import REAL, curve, page, plot, says
from _t6_07 import FULL, figure, same, tanks_f

H = 2.7
for _t, _v in ((5, 0.26), (10, 0.59), (20, 0.91)):
    same(tanks_f(2, _t / 10), _v, 2)


@figure("t6-07-check-read-f", size=(FULL, H), kind="graph",
        alt="A curve F of t on a grid, from 0 to 40 minutes. It climbs in the shape of an S: about 0.26 at 5 minutes, 0.59 at 10, 0.91 at 20, and close to 1 from 30 on.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.4, 12.2, 5.7), (0, 40), (0, 1), (0, 5, 10, 15, 20, 25, 30, 35, 40), (0, 0.2, 0.4, 0.6, 0.8, 1), "minutes", "$F(t)$", grid=True)
    curve(c, at, lambda t: tanks_f(2, t / 10), 0, 40, colour=REAL, width=2.4)
    says(c, 13.3, 0.3, "computed, two tanks in a row")
