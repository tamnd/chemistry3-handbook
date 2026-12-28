"""T6, Chapter 1, problems. Three curves without a name: order one half, one and two."""

from _t6 import GREY, REAL, TANK, TUBE, curve, page, plot, says, words
from _t6_01 import FULL, figure

H = 3.0


@figure("t6-01-problem-three-curves", size=(FULL, H), kind="graph",
        alt="Three curves of c zero over r against the conversion, on a grid, all from 1 at the start. At 60 percent the lowest stands at 1.6, the middle one at 2.5 and the highest at 6.3.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.4, 10.4, 6.5), (0, 0.8), (0, 8), (0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8), (0, 1, 2, 3, 4, 5, 6, 7, 8), "conversion", r"$c_0/r$, in units of its value at the start", grid=True)
    for n, end, name, colour, y in ((0.5, 0.8, "P", REAL, None), (1, 0.8, "Q", TANK, None), (2, 0.646, "R", TUBE, 8.0)):
        curve(c, at, lambda x, n=n: (1 - x) ** -n, 0, end, colour=colour, width=2.2)
        p = at(end, (1 - end) ** -n)
        words(c, p[0] + 0.15, p[1] + (0.3 if y else 0), name, pos="right", colour=colour)
    assert round(0.4 ** -0.5, 1) == 1.6 and round(0.4 ** -1, 1) == 2.5 and round(0.4 ** -2, 2) == 6.25
    says(c, 13.3, 7.2, "computed")
    assert GREY
