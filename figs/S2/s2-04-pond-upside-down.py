"""S2, Chapter 4, fig:boa-pond-upside-down. The thought of a pond with its ice on the bottom."""

from _s2 import CM, Art, ground, page, person, spline
from _s2_04 import SEA, fish, under

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-04-pond-upside-down", size=(FULL, 2.8), kind="drawing",
        alt="Sam thinks. In his thought there is a pond with thick ice on its bottom. Only a thin layer of water is over the ice, and three "
            "fish crowd in it.")
def pond_upside_down(c):
    page(c, FULL, 2.8)
    ground(c, 0.05, 0.05, 13.41, CM * 2.8 - 0.05, floor=0.9)
    person(c, "sam", (1.9, 0.55), 0.72, left=(-1.0, 2.0), right=(0.75, 4.25), mood="o", look=(1.0, 0.8))
    a = Art(c)
    for x, y, r in ((3.45, 5.0, 0.16), (3.95, 5.3, 0.25)):
        a.dot((x, y), r, "#FFFFFF", "#9AA3AF", 1.3)
    a.shape(spline([(4.4, 3.0), (4.35, 5.0), (5.3, 6.4), (7.2, 6.6), (9.2, 6.75), (11.3, 6.5), (12.8, 5.8), (13.1, 4.0), (12.8, 1.9), (11.3, 1.0), (8.8, 0.8), (6.3, 0.95), (4.9, 1.6)]), "#FFFFFF", "#9AA3AF", 1.6)
    pond = spline([(5.0, 5.0), (5.25, 3.6), (6.1, 2.2), (7.6, 1.55), (9.8, 1.55), (11.4, 2.2), (12.3, 3.6), (12.5, 5.0)], closed=False)
    a.shape(pond, SEA, None)
    a.made(under(pond, 3.95), "ice", seed=6)
    a.stroke(pond, "#6E5230", 2.4, soft=False)
    a.stroke([(5.0, 5.0), (12.5, 5.0)], "#4A9CC7", 2.2, soft=False)
    for x, s, t in ((6.5, 0.5, False), (8.7, 0.58, True), (10.9, 0.52, False)):
        fish(Art(c, (x, 4.5), s, flip=t))
