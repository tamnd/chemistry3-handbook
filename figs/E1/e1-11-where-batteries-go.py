"""E1, Chapter 11, fig:led-where-batteries-go. The way of an old battery to the collection."""

from _e1 import page
from _e1_11 import OXIDE, battery, box, cross, tick, words

from chb.figlib import BACK, FULL, figure, tint


def bin_(c, x, y, colour):
    c.path([(x - 0.6, y + 1.5), (x + 0.6, y + 1.5), (x + 0.48, y), (x - 0.48, y)], closed=True, color="ink", width=1.0, fill=tint(colour, 0.65))
    c.rounded_rect(x - 0.7, y + 1.5, x + 0.7, y + 1.7, 0.06, color="ink", width=1.0, fill=tint(colour, 0.4))


@figure("e1-11-where-batteries-go", size=(FULL, 1.7), kind="drawing",
        alt="Three steps in a row: a battery with tape on both ends, a small bag with one battery, a box with the words old batteries and a green tick. At the "
            "right, apart from them, a waste bin with a red cross.")
def way(c):
    page(c, FULL, 1.7)
    y = 2.5
    battery(c, 0.55, y - 0.3, 2.35, y + 0.3)
    for a, b in ((0.4, 0.8), (2.1, 2.6)):
        c.rounded_rect(a, y - 0.38, b, y + 0.38, 0.05, color="#A16207", width=0.9, fill=tint("#CA8A04", 0.45))
    words(c, 1.5, 0.75, ["tape on", "the ends"])
    c.arrow((2.85, y), (3.55, y), width=1.3)
    c.rounded_rect(3.8, y - 0.75, 6.0, y + 0.7, 0.1, color="#0369A1", width=1.0, fill="#EFF6FF", layer=BACK)
    c.segment((3.8, y + 0.48), (6.0, y + 0.48), color="#0369A1", width=1.8)
    battery(c, 4.1, y - 0.42, 5.6, y + 0.12)
    words(c, 4.9, 0.75, ["a bag", "for each one"])
    c.arrow((6.25, y), (6.95, y), width=1.3)
    box(c, 7.2, y - 0.75, 9.7, y + 0.75, fill=tint(OXIDE, 0.82), color=OXIDE, width=1.2)
    words(c, 8.45, y, ["old", "batteries"])
    c.segment((7.9, y + 0.75), (9.0, y + 0.75), color="ink", width=3.0)
    tick(c, 9.45, y + 1.25, 0.26)
    words(c, 8.45, 0.75, ["the shop or", "the collection"])
    c.segment((10.45, 0.4), (10.45, 4.0), color="light", width=0.8)
    bin_(c, 11.9, y - 0.85, "#6B7280")
    cross(c, 11.9, y - 0.1, 0.42)
    words(c, 11.9, 0.75, ["not into", "the waste"])
