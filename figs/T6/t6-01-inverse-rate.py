"""T6, Chapter 1, section 4. One over the rate against the conversion, first order."""

from _t6 import REAL, curve, mark, page, plot, says, words
from _t6_01 import FULL, figure, first

H = 2.95


@figure("t6-01-inverse-rate", size=(FULL, H), kind="graph",
        alt="The time for one more step, c zero over r, against the conversion from 0 to 95 percent, for a first-order reaction. The curve is 1 at the start, 2 at 50 percent, 5 at 80, 10 at 90 and shoots up to 20 at 95.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.4, 11.0, 6.3), (0, 100), (0, 20), (0, 20, 40, 60, 80, 100), (0, 5, 10, 15, 20), r"conversion in \%", r"$c_0/r$, in units of $1/k$", grid=True)
    curve(c, at, lambda x: first(x / 100), 0, 95, colour=REAL, width=2.4)
    for x, v in ((0, 1), (50, 2), (80, 5), (90, 10)):
        assert abs(first(x / 100) - v) < 1e-9
        p = at(x, v)
        mark(c, *p, REAL)
        words(c, p[0] + (-0.15 if x else 0.12), p[1] + 0.32, str(v), pos="left" if x else "right", colour=REAL)
    words(c, 11.3, at(0, 16)[1], ["the last", "molecules", "wait longest"], pos="right")
    says(c, 11.0, 6.9, "computed")
