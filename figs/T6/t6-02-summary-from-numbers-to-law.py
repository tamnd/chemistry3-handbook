"""T6, Chapter 2, fig:rfd-summary-from-numbers-to-law. The round of the chapter: measure, try a law, look at the leftovers, plan the next run; and the way out to the vessel."""

from _t6 import RIGHT, curve, page, says, words
from _t6_02 import card, readings
from _vessels import tank

from chb.figlib import FULL, figure


@figure("t6-02-summary-from-numbers-to-law", size=(FULL, 3.5), kind="story",
        alt="Four cards in a ring joined by arrows: measure, try a law, look at what is left over, plan the next run, and back to "
            "measure. An arrow leaves the ring from the leftovers to a stirred tank, with the words no pattern, and the range "
            "reaches the vessel.")
def views(c):
    page(c, FULL, 3.5)
    W, H = 3.5, 1.5
    spots = {"m": (2.2, 6.9), "t": (7.0, 6.9), "l": (7.0, 3.0), "p": (2.2, 3.0)}
    text = {"m": ("measure", "a curve, points or a sum"), "t": ("try a law", "fit the curve, not the line"), "l": ("look at what is left", "a bow says no"), "p": ("plan the next run", "go where the laws part")}
    for k, (x, y) in spots.items():
        card(c, x - 2.0, y - 0.75, x + 2.0, y + 0.75)
        words(c, x, y + 0.27, text[k][0])
        words(c, x, y - 0.27, text[k][1], colour="mutedtext")
    c.arrow((4.28, 6.9), (4.92, 6.9), width=1.8)
    c.arrow((7.0, 6.07), (7.0, 3.83), width=1.8)
    c.arrow((4.92, 3.0), (4.28, 3.0), width=1.8)
    c.arrow((2.2, 3.83), (2.2, 6.07), width=1.8)
    words(c, 4.6, 4.95, ["round again until", "the vessel is safe"], colour="mutedtext")
    tank(c, 11.6, 4.9, w=1.9, h=1.9, reach=0.45)
    c.path([(9.08, 3.0), (11.6, 3.0), (11.6, 4.75)], width=1.8, arrow="->", color=RIGHT)
    words(c, 11.2, 2.2, ["no pattern is left, and", "the readings reach the vessel"], colour=RIGHT)
    words(c, 2.2, 1.2, "spread, repeat, mix the order", colour="mutedtext")
    says(c, 13.2, 0.35, "not to scale")
