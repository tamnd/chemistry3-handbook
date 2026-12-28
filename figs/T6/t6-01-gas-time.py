"""T6, Chapter 1, section 6. The conversion with and without the growth of the gas."""

from _t6 import GREY, TANK, TUBE, curve, mark, page, plot, root, says, words
from _t6_01 import FULL, GAS2, figure, gas_tank, gas_tube, same, tank_x, tube_x

H = 3.0


@figure("t6-01-gas-time", size=(FULL, H), kind="graph",
        alt="The conversion against k times tau from 0 to 4 for a gas that becomes two. Two dotted curves belong to a stream that keeps its volume: tube and tank. The two full curves of the growing gas lie lower. At 2 chances the tube gives 75 percent and not 86, the tank 56 and not 67.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.4, 10.4, 6.5), (0, 4), (0, 100), (0, 1, 2, 3, 4), (0, 20, 40, 60, 80, 100), r"$k\tau$, with the volume flow at the inlet", r"conversion in \%", grid=True)
    for f, colour in ((tube_x, TUBE), (tank_x, TANK)):
        curve(c, at, lambda x, f=f: 100 * f(x), 0, 4, colour=colour, width=1.4, dash="dotted")
    for f, colour in ((gas_tube, TUBE), (gas_tank, TANK)):
        end = root(lambda x, f=f: f(x) - 4, 0.01, 0.999)
        c.path([at(f(end * i / 150), 100 * end * i / 150) for i in range(151)], color=colour, width=2.4)
    low = root(lambda x: gas_tank(x) - 2, 0.01, 0.99)
    same(100 * low, 56, 0)
    same(100 * GAS2, 75, 0)
    for v, colour, t in ((GAS2, TUBE, "75"), (low, TANK, "56")):
        p = at(2, 100 * v)
        mark(c, *p, colour)
        words(c, p[0] + 0.15, p[1] - 0.3, t, pos="right", colour=colour)
    words(c, 10.8, 5.3, ["dotted: volume", "stays the same"], pos="right", colour=GREY)
    words(c, 10.8, 3.9, ["full: one gas", "becomes two"], pos="right")
    words(c, 10.8, 6.5, "tube", pos="right", colour=TUBE)
    words(c, 10.8, 2.9, "tank", pos="right", colour=TANK)
    says(c, 13.3, 7.2, "computed, first order, constant pressure")
