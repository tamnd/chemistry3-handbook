"""T1, Chapter 12, exercises. A map of an invented town with a paper mill on a river. The reader draws the lines."""

import math

from _t1 import BACK, page
from _t1_12 import GREY, LAND, WATER, ears, house, person, tint, truck, words, works

from chb.figlib import FULL, figure

H = 3.3


def bank(x):
    """The height of the river at x."""
    return 4.3 + 0.55 * math.sin(0.55 * x + 0.4)


@figure("t1-12-problem-line-of-a-town", size=(FULL, H), kind="drawing",
        alt="A map. A river flows from left to right through the middle, with an arrow. Above it on the left stands a paper mill, and a pipe goes from it into the river. To the right of the mill a road with houses and trucks leads along the river to a town in the upper right corner. Below the river, downstream of the mill, lie a bathing place and then a farm with a field.")
def way(c):
    page(c, FULL, H)
    c.view(0, 2.54 * FULL, 0.65, 0.65 + 2.54 * H)
    xs = [0.1 + 13.26 * k / 80 for k in range(81)]
    c.path([(x, bank(x) + 0.42) for x in xs] + [(x, bank(x) - 0.42) for x in reversed(xs)], closed=True, color=WATER, width=1.0, fill=tint(WATER, 0.72), layer=BACK)
    c.path([(x, bank(x)) for x in xs if 0.5 < x < 1.7], color=WATER, width=1.4, arrow="->")
    words(c, 1.3, 3.75, "river", colour=WATER)
    works(c, 0.9, 5.9, 1.0)
    words(c, 2.3, 8.35, "paper mill")
    c.path([(3.2, 5.85), (3.2, bank(3.2) + 0.2)], color=GREY, width=1.6, arrow="->")
    words(c, 3.35, 5.45, "waste water", pos="right", gap=1)
    # the road
    road = [(3.95, 6.05), (6.0, 6.05), (8.2, 6.35), (10.2, 6.6), (13.3, 6.6)]
    c.path(road, color=GREY, width=5.0)
    c.path(road, color="white", width=3.2)
    truck(c, 5.0, 6.0, 0.42)
    for x, y in ((6.7, 6.6), (7.5, 6.75), (8.3, 6.9)):
        house(c, x, y, 0.55)
    words(c, 7.3, 7.85, "road with houses")
    for k in range(5):
        house(c, 10.1 + 0.72 * k, 7.0, 0.6)
    for k in range(4):
        house(c, 10.45 + 0.72 * k, 5.55, 0.6)
    words(c, 11.5, 8.1, "town")
    # below the river
    c.path([(4.7, 2.55), (7.0, 2.55)], color="#C9A227", width=3.0)
    for x in (5.1, 5.7, 6.4):
        person(c, x, 2.6, 0.62)
    words(c, 5.85, 2.05, "bathing place")
    house(c, 9.0, 1.75, 1.0, LAND)
    ears(c, 10.1, 1.75, 9, 0.31, 0.55)
    c.segment((9.9, 1.75), (12.8, 1.75), color=LAND, width=1.0)
    words(c, 10.7, 1.25, "farm")
