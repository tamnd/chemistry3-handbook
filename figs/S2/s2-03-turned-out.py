"""S2, Chapter 3, fig:bck-turned-out. Three pots and the three blocks of ice that came out of them, in another order."""

from _s2 import CM, MAIN, TABLE, TABLE_EDGE, WALL, Art, box, ground, page
from _s2_03 import ice, pot
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-03-turned-out", size=(FULL, 2.9), kind="drawing",
        alt="In the upper row stand three empty clear pots: a round bowl, a long box and a pan like a star. In the lower row lie three blocks of ice in another "
            "order: a star, a round one and a long one.")
def turned_out(c):
    page(c, FULL, 2.9)
    h = CM * 2.9 - 0.05
    a = ground(c, 0.05, 0.05, 13.41, h, wall=WALL)
    for y in (3.95, 0.3):
        a.shape(box(0.4, y, 13.06, y + 0.35, 0.08), TABLE, TABLE_EDGE, 1.2)
    for x, kind in ((2.6, "bowl"), (6.75, "box"), (11.0, "star")):
        pot(Art(c, (x, 5.65 if kind == "star" else 4.33), 1.2), kind, None)
    for x, kind in ((2.6, "star"), (6.75, "bowl"), (11.0, "box")):
        ice(Art(c, (x, 2.05 if kind == "star" else 0.68), 1.2), kind)
    c.path(box(0.05, 0.05, 13.41, h, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
