"""T6, Chapter 1, section 2. The conversion of a stirred tank against the number of chances, first order."""

from _t6 import GREY, TANK, curve, mark, page, plot, says, words
from _t6_01 import FULL, figure, tank_x

H = 2.9
SHOWN = ((1, "50"), (2, "67"), (4, "80"), (9, "90"))


@figure("t6-01-tank-against-chances", size=(FULL, H), kind="graph",
        alt="The conversion of a stirred tank against k times tau from 0 to 10. The curve rises fast and then slower and slower: 50 percent at 1, 67 at 2, 80 at 4, 90 at 9. It never reaches the line of 100 percent.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.4, 11.4, 6.3), (0, 10.5), (0, 100), (0, 1, 2, 4, 6, 8, 10), (0, 20, 40, 60, 80, 100), r"$k\tau$, the number of chances", r"conversion in \%", grid=True)
    c.segment(at(0, 100), at(10.5, 100), color=GREY, width=0.9, dash="dotted")
    curve(c, at, lambda x: 100 * tank_x(x), 0, 10.5, colour=TANK, width=2.4)
    for x, t in SHOWN:
        assert f"{100 * tank_x(x):.0f}" == t
        p = at(x, 100 * tank_x(x))
        mark(c, *p, TANK)
        words(c, p[0] + 0.12, p[1] - 0.3, t, pos="right", colour=TANK)
    words(c, 11.55, at(0, 100 * tank_x(10.5))[1], ["stirred", "tank"], pos="right", colour=TANK)
    says(c, 11.4, 1.8, "computed, first order")
