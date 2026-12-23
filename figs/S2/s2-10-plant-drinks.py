"""S2, Chapter 10, fig:wtr-plant-drinks. A plant that hangs, gets water, and stands again."""

from _s2 import Art, drop, page, strip
from _s2_10 import can_of_water, plant

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-10-plant-drinks", size=(FULL, 2.6), kind="drawing",
        alt="Three pictures of a plant in a pot on a table. One: its leaves hang down over the pot. Two: water runs from a watering can onto the earth in "
            "the pot. Three: the stalks stand up, and the leaves are green.")
def plant_drinks(c):
    page(c, FULL, 2.6)
    for k, b in enumerate(strip(c, 3, FULL, 2.6, top=1.7)):
        x, y = b[0], b[1]
        plant(Art(c, (x + (1.8 if k == 1 else 2.12), y + 0.7), 0.92), 1.0 if k == 2 else 0.0)
        if k == 1:
            can_of_water(Art(c, (x + 3.32, y + 3.1), 0.8, turn=25))
            for u, v in ((1.65, 3.2), (1.85, 2.9), (1.62, 2.6), (1.82, 2.3), (1.7, 1.95)):
                drop(Art(c), (x + u, y + v), 0.11)
