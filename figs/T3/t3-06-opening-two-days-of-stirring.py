"""T3, Chapter 6, fig:nrj-opening-two-days-of-stirring. A flask that stirs for two days, and the water that has to leave."""

from _t3 import ENERGY, MARK, MASS, WATER, arrow, page, square, words
from _t3_06 import clock, vessel
from chb.figlib import FULL, figure


@figure("t3-06-opening-two-days-of-stirring", size=(FULL, 3.2), kind="drawing",
        alt="Left: a flask with a stirrer stands on a table. A thermometer shows 20 °C, and two clocks stand for two days. Right: "
            "49 blue squares, each one kilogram of water, in seven rows of seven. Red wavy arrows push from below, and arrows lead "
            "up to the word steam. Beside them lies one grey square, one kilogram of product.")
def views(c):
    page(c, FULL, 3.2)
    c.segment((0.5, 1.5), (5.9, 1.5), color="ink", width=2.0)
    vessel(c, 2.6, 1.55, 2.5, 2.7, level=0.72)
    c.segment((3.45, 2.3), (3.45, 5.4), color="ink", width=3.2, layer=MARK)
    c.circle((3.45, 2.2), 0.13, fill=ENERGY, color=ENERGY, layer=MARK)
    words(c, 3.65, 5.2, "20 °C", pos="right")
    for x in (1.35, 3.0):
        clock(c, x, 6.65, 0.62, 0, 11.999)
    words(c, 3.8, 6.65, "two days", pos="right")
    words(c, 3.2, 0.9, "it stays at 20 °C")
    a = 0.5
    for i in range(49):
        square(c, 7.0 + (i % 7) * a, 1.95 + (i // 7) * a, a, WATER)
    for x in (7.6, 8.75, 9.9):
        arrow(c, [(x, 0.75), (x, 1.85)], "energy")
        arrow(c, [(x, 5.55), (x, 6.6)], colour=WATER)
    words(c, 8.75, 6.95, "steam", colour=WATER)
    square(c, 11.75, 1.95, a, MASS)
    words(c, 12.0, 1.45, "1 kg", colour=MASS)
    words(c, 12.0, 0.95, "product", colour=MASS)
    words(c, 11.95, 4.6, ["49 kg", "water"], colour=WATER)
    words(c, 8.75, 0.4, "127 MJ of heat", colour=ENERGY)
