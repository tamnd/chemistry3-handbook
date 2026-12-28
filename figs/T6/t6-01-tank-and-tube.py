"""T6, Chapter 1, section 3. The conversion of a tank and of a tube against the number of chances."""

from _t6 import TANK, TUBE, curve, mark, page, plot, says, words
from _t6_01 import FULL, figure, same, tank_x, tube_x

H = 2.95


@figure("t6-01-tank-and-tube", size=(FULL, H), kind="graph",
        alt="The conversion against k times tau from 0 to 6 for both vessels. The tube is always higher. At 2 chances the tube has 86 percent and the tank 67. At 6 the tube has nearly 100 and the tank 86.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.4, 11.2, 6.4), (0, 6), (0, 100), (0, 1, 2, 3, 4, 5, 6), (0, 20, 40, 60, 80, 100), r"$k\tau$, the number of chances", r"conversion in \%", grid=True)
    curve(c, at, lambda x: 100 * tank_x(x), 0, 6, colour=TANK, width=2.4)
    curve(c, at, lambda x: 100 * tube_x(x), 0, 6, colour=TUBE, width=2.4)
    same(100 * tank_x(6), 86, 0)
    a, b = at(2, 100 * tank_x(2)), at(2, 100 * tube_x(2))
    c.segment(a, b, color="mutedtext", width=0.9, dash="dotted")
    mark(c, *a, TANK)
    mark(c, *b, TUBE)
    words(c, a[0] + 0.15, a[1] - 0.3, "67", pos="right", colour=TANK)
    words(c, b[0] - 0.15, b[1] + 0.3, "86", pos="left", colour=TUBE)
    words(c, 11.35, at(0, 100 * tube_x(6))[1], "tube", pos="right", colour=TUBE)
    words(c, 11.35, at(0, 100 * tank_x(6))[1], "tank", pos="right", colour=TANK)
    says(c, 11.2, 1.8, "computed, first order")
