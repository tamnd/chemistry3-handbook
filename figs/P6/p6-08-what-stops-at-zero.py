"""P6, Chapter 8, fig:qui-what-stops. The things that go to zero with the temperature, and those that stay."""

from _p6_08 import FULL, GREY, STORE, WAY, card, page, words

from chb.figlib import figure

STOPS = ("the choice of levels", "the entropy of the shaking", "the heat for one degree", "the warmth that comes out")
STAYS = ("half a step for each tone", "the width of each place", "the speed in the lowest state", "the distances in the crystal")


@figure("p6-08-what-stops-at-zero", size=(FULL, 2.6), kind="map",
        alt="Two columns with four cards each. Goes to zero: the choice of levels, the entropy of the shaking, the heat for one degree, the "
        "warmth that comes out. Stays: half a step for each tone, the width of each place, the speed in the lowest state, the distances "
        "in the crystal.")
def f(c):
    page(c, FULL, 2.6)
    for x, head, rows, color in ((0.3, "goes to zero", STOPS, STORE), (7.0, "stays", STAYS, WAY)):
        words(c, x + 3.05, 6.15, head, color=color)
        for i, s in enumerate(rows):
            y = 4.75 - 1.3 * i
            card(c, x, y, x + 6.1, y + 0.95, s, color=color, k=0.92)
    c.segment((6.7, 0.7), (6.7, 6.3), color=GREY, width=0.6)
