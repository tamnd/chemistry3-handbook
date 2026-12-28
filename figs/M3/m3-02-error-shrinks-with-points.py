"""M3, Chapter 2, Section 2.6. The error of a share against the number of points."""

# names
import math

from _m3 import METAL, curve, mark, page, powers, says, words

from chb.figlib import FULL, figure
# end

H = 2.5


@figure("m3-02-error-shrinks-with-points", size=(FULL, H), kind="graph",
        alt="A straight line falls on axes with powers of ten, from 14 percent at 10 points to 0.45 percent at 10,000 points. Squares mark 4.5 percent at 100 points and 2.2 percent at 400 points.")
def draw(c):
    page(c, FULL, H)
    at = powers(c, (1.7, 1.4, 12.2, 5.2), (10, 1e4), (0.1, 100), [(1, "10"), (2, "100"), (3, "1000"), (4, "10,000")], [(-1, "0.1"), (0, "1"), (1, "10"), (2, "100")],
                "number of points", "error of the share, in percent")
    def s(n):
        return 100 * math.sqrt(0.28 * 0.72 / n)
    curve(c, lambda e, y: at(10**e, y), lambda e: s(10**e), 1.0, 4.0, METAL, 2.2)
    for n, name in ((100, "100 points: 4.5"), (400, "400 points: 2.2")):
        p = at(n, s(n))
        mark(c, *p, r=0.09)
        if n == 100:
            words(c, p[0] - 0.15, p[1] - 0.4, name, pos="left")
        else:
            words(c, p[0] + 0.1, p[1] + 0.4, name, pos="right")
    says(c, 13.35, 0.2, "computed for a share of 28 percent")
