"""P8, Chapter 10, fig:stl-lab-cups. The two cups and the light."""

from _p8_10 import BACK, GRAIN, ORANGE, arrow, page, tint, words

from chb.figlib import figure


@figure("p8-10-lab-two-glasses", size=(5.3, 2.8), kind="drawing",
     alt="Left the two cups from the front, marked S and M, both white and filled equally high. A phone on its long edge stands at the left, and its light goes through both cups. Right the same table from above: the phone, two circles in a row, and an eye in front of them.")
def lab_two_glasses(c):
    page(c, 5.3, 2.8)
    c.segment((0.3, 1.0), (7.6, 1.0), color="ink", width=1.2)
    c.polygon([(0.55, 1.05), (0.8, 1.05), (0.8, 2.3), (0.55, 2.3)], fill="ink", color="ink", width=1.0)
    for s in (1.35, 1.95):
        c.path([(0.95, s + 0.1), (1.7, s + 0.2)], color=ORANGE, width=1.2, arrow="->")
    words(c, 0.95, 2.75, "phone")
    for x, n in ((2.0, "S"), (4.9, "M")):
        c.polygon([(x + 0.18, 1.05), (x + 1.92, 1.05), (x + 2.06, 4.0), (x + 0.04, 4.0)], fill=tint(GRAIN, 0.8), color=None, width=0, layer=BACK)
        c.path([(x, 4.7), (x + 0.2, 1.05), (x + 1.9, 1.05), (x + 2.1, 4.7)], color="ink", width=1.4)
        c.segment((x + 0.04, 4.0), (x + 2.06, 4.0), color="muted", width=0.9)
        words(c, x + 1.05, 2.9, n)
    words(c, 3.05, 5.15, "starch")
    words(c, 5.95, 5.15, "milk")
    words(c, 4.2, 6.1, "from the front")
    c.segment((8.0, 0.5), (8.0, 6.4), color="muted", width=0.7)
    words(c, 10.7, 6.1, "from above")
    c.polygon([(8.5, 3.2), (8.7, 3.2), (8.7, 4.7), (8.5, 4.7)], fill="ink", color="ink", width=1.0)
    for y in (3.75, 4.15):
        c.path([(8.8, y), (9.4, y)], color=ORANGE, width=1.2, arrow="->")
    for x, n in ((10.25, "S"), (12.0, "M")):
        c.circle((x, 3.95), 0.7, fill=tint(GRAIN, 0.8), color="ink", width=1.3)
        words(c, x, 3.95, n)
    c.path([(10.6, 1.5), (11.12, 1.83), (11.64, 1.5), (11.12, 1.2), (10.6, 1.5)], color="ink", width=1.3, smooth=True)
    c.circle((11.12, 1.52), 0.13, fill="ink", color="ink")
    c.path([(11.12, 2.0), (11.12, 3.0)], color="muted", width=1.0, dash="dashed", arrow="->")
    words(c, 11.12, 0.65, "you look from here")
