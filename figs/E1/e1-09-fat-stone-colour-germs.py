"""E1, Chapter 9, fig:scl-bathroom. Four kinds of dirt in one bathroom."""

from _e1 import WATER, page
from _e1_09 import BAD, IRON, STONE, quad
from _e1_09b import FATC

from chb.figlib import FILL, FULL, MAIN, figure, tint


@figure("e1-09-fat-stone-colour-germs", size=(FULL, 2.4), kind="drawing",
        alt="A bathroom with a tub, a towel and a toilet. Number 1 is a pale crust at the tap of the tub, number 2 a brown band on the wall of the "
            "tub, number 3 a spot of colour on the towel, number 4 the handle of the toilet, where nothing is seen.")
def bathroom(c):
    page(c, FULL, 2.4)
    c.segment((0.1, 0.5), (13.3, 0.5), color="muted", width=0.8)
    # the tub, cut open, with its tap
    c.path([(0.5, 2.9), (0.8, 2.75), (1.1, 1.0), (4.9, 1.0), (5.3, 2.75), (5.6, 2.9)], color=IRON, width=2.4)
    for x in (1.5, 4.5):
        c.segment((x, 0.98), (x, 0.52), color=IRON, width=3)
    for a, b in (((0.93, 2.2), (0.98, 1.9)), ((5.08, 2.2), (5.02, 1.9))):
        c.segment(a, b, color=FATC, width=5, layer=MAIN)
    c.path([(0.35, 3.9), (1.7, 3.9), (1.7, 3.5)], color=IRON, width=5)
    c.path([(1.52, 3.52), (1.5, 3.3), (1.65, 3.38), (1.72, 3.22), (1.8, 3.38), (1.9, 3.3), (1.88, 3.52)], closed=True, color=STONE, width=0.8, fill=tint(STONE, 0.55), layer=MAIN)
    # the towel
    c.segment((6.4, 4.4), (8.6, 4.4), color=IRON, width=2.4)
    quad(c, 6.7, 1.7, 8.3, 4.45, color=WATER, width=1.0, fill=tint(WATER, 0.88), layer=FILL)
    c.path([(7.2, 2.9), (7.45, 3.2), (7.8, 3.1), (7.9, 2.75), (7.6, 2.5), (7.3, 2.6)], closed=True, color=None, fill="#A21CAF", layer=MAIN)
    # the toilet
    quad(c, 11.6, 2.2, 12.6, 4.0, color=IRON, width=1.6, fill=tint(IRON, 0.92), layer=FILL)
    c.path([(9.7, 2.2), (11.6, 2.2), (11.4, 1.4), (11.0, 1.0), (11.0, 0.52), (10.3, 0.52), (10.3, 1.0), (9.9, 1.5)], closed=True, color=IRON, width=1.6, fill=tint(IRON, 0.92), layer=FILL)
    c.segment((11.75, 3.75), (12.1, 3.75), color=IRON, width=4, layer=MAIN)
    for p, to, words, pos in (((2.6, 4.3), (1.95, 3.5), "1. stone", "right"), ((2.6, 2.0), (1.1, 2.05), "2. fat and soap", "right"), ((8.9, 3.4), (7.95, 2.95), "3. colour", "right"),
                              ((11.1, 4.9), (11.85, 3.9), "4. germs", "above")):
        c.segment(p, to, color="muted", width=0.7)
        c.text(p, words, pos=pos)
