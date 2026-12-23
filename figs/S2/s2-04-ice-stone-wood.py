"""S2, Chapter 4, fig:boa-ice-stone-wood. Ice, a stone and a piece of wood in water."""

from _s2 import CM, TABLE, Art, box, ground, page, spline
from _s2_04 import basin, floating, ice

from chb.figlib import FULL, figure

COLOURS = "real"
STONE = spline([(-1.05, 0.08), (0, 0.0), (1.0, 0.1), (1.12, 0.6), (0.7, 1.15), (-0.1, 1.3), (-0.85, 1.0), (-1.18, 0.5)])


@figure("s2-04-ice-stone-wood", size=(FULL, 2.5), kind="drawing",
        alt="A large clear bowl with water on a table. A block of ice floats, and only a little of it is over the water. A grey stone lies on "
            "the bottom. A piece of wood floats too, and about half of it is over the water.")
def ice_stone_wood(c):
    page(c, FULL, 2.5)
    ground(c, 0.05, 0.05, 13.41, CM * 2.5 - 0.05, floor=1.9, under=TABLE)

    def things(a):
        ice(a, *floating(-3.1, 2.6, 1.7, 3.6))
        x0, y0, x1, y1 = floating(3.1, 2.7, 0.8, 3.6, 0.45)
        a.made(box(x0, y0, x1, y1, 0.1), "wood")
        a.sub((0.1, 0.08), 1.15).made(STONE, "stone")

    basin(Art(c, (6.73, 0.9)), 5.4, 4.6, 3.6, things)
