"""T6, Chapter 1, section 5. The sum of tank and tube against the place of the cut (the still picture of a moving one)."""

from _t6 import REAL, TANK, TUBE, curve, mark, page, plot, says, words
from _t6_01 import BEST, FULL, OWN, figure, same, tank_need, tube_need

H = 2.9


def both(x):
    return tank_need(OWN, x) + tube_need(OWN, 0.9, x)


@figure("t6-01-place-the-cut", size=(FULL, H), kind="graph",
        alt="The volume of a tank and a tube together, for 90 percent at the end, against the conversion at which the stream goes from the tank to the tube. With no tank it is 6.8. It falls to 4.2 near 50 percent, is nearly flat between 30 and 65 percent, and rises to 10 when the tank does everything.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.4, 9.8, 6.2), (0, 0.9), (0, 10), (0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9), (0, 2, 4, 6, 8, 10), "conversion at the cut", r"$kC\tau$ of both vessels together", grid=True)
    c.path([at(x, both(x)) for x in [0.0005 * i for i in range(20)] + [0.01 + 0.89 * i / 100 for i in range(101)]], color=REAL, width=2.4)
    for x, v, colour, name, dx, dy in ((0, 6.80, TUBE, "only a tube: 6.8", 0.35, 0.3), (0.9, 9.99, TANK, "only a tank: 10.0", -0.2, 0.3), (BEST, 4.17, "ink", "the best cut: 4.2", 0, -0.4)):
        same(both(x), v, 2)
        p = at(x, both(x))
        mark(c, *p, colour)
        words(c, p[0] + dx, p[1] + dy, name, pos="right" if x == 0 else "left" if x == 0.9 else "center", colour=colour)
    assert both(0.3) < 4.45 and both(0.65) < 4.45
    words(c, 10.2, at(0, 4.4)[1], ["From 0.3 to 0.65", "it hardly matters", "where you cut."], pos="right")
    says(c, 13.3, 7.0, "computed, invented reaction")
