"""S2, Chapter 2, fig:thw-where-it-melts. The block cut open: wet outside, dry and hard in the middle."""

from _s2 import CM, INK, TABLE, WATER, WATER_EDGE, Art, box, ground, page, spline
from _s2_ice import CRACK, ICE, ICE_LINE

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-02-where-it-melts", size=(FULL, 2.5), kind="drawing",
        alt=("A block of ice on a plate, cut open and seen from the side. Its corners are round. A thin blue skin of water lies all round "
             "the ice and runs down into a puddle on the plate. The middle is ice with white cracks. The words are wet at the skin and hard "
             "in the middle."))
def where_it_melts(c):
    page(c, FULL, 2.5)
    b = (0.05, 0.05, CM * FULL - 0.05, CM * 2.5 - 0.05)
    a = ground(c, *b, floor=0.95, under=TABLE)
    c.path(box(*b, 0.3), closed=True, color="#C9B99C", width=1.0, layer=2)
    a = Art(c, (6.7, 1.0))
    a.shape(spline([(-4.0, 0.55), (-3.3, 0.16), (-1.5, 0.0), (1.5, 0.0), (3.3, 0.16), (4.0, 0.55), (3.9, 0.62), (3.2, 0.36), (1.5, 0.24), (-1.5, 0.24), (-3.2, 0.36), (-3.9, 0.62)]), "#FFFFFF", "#5B6472", 1.4)
    a.shape([(-3.6, 0.52), (3.6, 0.52), (3.2, 0.37), (2.4, 0.28), (1.5, 0.24), (-1.5, 0.24), (-2.4, 0.28), (-3.2, 0.37)], WATER, WATER_EDGE, 1.1)


    def body(k, d):
        return spline([(-k * 2.05, 0.27 + d), (-k * 2.2, 1.6), (-k * 2.05, 2.75), (-k * 1.45, 3.35 - d), (0, 3.5 - d), (k * 1.45, 3.35 - d), (k * 2.05, 2.75), (k * 2.2, 1.6), (k * 2.05, 0.27 + d), (0, 0.22 + d)])


    a.shape(body(1.0, 0.0), WATER, WATER_EDGE, 1.3)
    a.shape(body(0.9, 0.2), ICE, ICE_LINE, 1.3)
    for q in ([(-1.3, 2.7), (-1.0, 2.2), (-1.2, 1.8), (-0.8, 1.3)], [(0.9, 2.8), (1.1, 2.3), (0.85, 1.9)], [(0.3, 1.2), (0.5, 0.9), (0.35, 0.65)], [(-0.4, 3.0), (-0.2, 2.6)]):
        a.stroke(q, CRACK, 2.6)
    for p, r in (((-0.5, 0.8), 0.07), ((1.35, 1.2), 0.06), ((-1.45, 1.1), 0.06), ((0.5, 2.6), 0.07), ((-0.75, 2.65), 0.05)):
        a.dot(p, r, "#FFFFFF", ICE_LINE, 0.9)
    a.word((0, 1.75), "hard", size="large")
    a.stroke([(2.15, 2.4), (3.55, 2.75)], INK, 1.2, soft=False)
    a.dot((2.1, 2.39), 0.06)
    a.word((4.05, 2.86), "wet", size="large")
    a.stroke([(2.7, 0.45), (3.4, 1.2)], INK, 1.2, soft=False)
    a.dot((2.68, 0.43), 0.06)
    a.word((4.3, 1.5), "puddle", size="large")
