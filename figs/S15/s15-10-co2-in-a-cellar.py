"""S15, Chapter 10, fig:lit-co2-in-a-cellar. A cellar with carbon dioxide, and nobody who goes down."""

from _s15 import MARK, page
from _s15_10 import F, HEAVY, WOOD, person, words

from chb.figlib import FILL, FULL, figure, tint

STAIRS = [(5.1, 0.6), (5.1, 1.05), (5.6, 1.05), (5.6, 1.5), (6.1, 1.5), (6.1, 1.95), (6.6, 1.95), (6.6, 2.4), (7.1, 2.4), (7.1, 2.85), (7.6, 2.85), (7.6, 3.35)]


@figure("s15-10-co2-in-a-cellar", size=(0.95 * FULL, 2.7), kind="drawing",
        alt="A cellar under the ground with an open stair. Barrels that ferment stand in the cellar, and a layer of carbon dioxide, coloured only here, fills it up to the height of a head. The cellar is empty of people. At the top, outside and away from the opening, a person telephones, and another one keeps people away.")
def draw(c):
    page(c, 0.95 * FULL, 2.7)
    g = 3.35
    c.path([(0.3, g), (1.3, g), (1.3, 0.6), (5.1, 0.6), *STAIRS, (7.6, g), (12.5, g), (12.5, 0.2), (0.3, 0.2)], closed=True, color=None, fill=tint(WOOD, 0.72), layer=FILL)
    c.path([(1.3, 0.6), (5.1, 0.6), *STAIRS[1:8], (1.3, 2.4)], closed=True, color=None, fill=tint(HEAVY, 0.72), layer=FILL)
    c.path([(0.3, g), (5.0, g)], width=1.6)
    c.path([(1.3, g), (1.3, 0.6), (5.1, 0.6), *STAIRS], width=1.3)
    c.path([(7.6, g), (12.5, g)], width=1.6)
    for x in (1.65, 3.0):
        c.path([(x + 0.12, 0.62), (x + 1.0, 0.62), (x + 1.12, 1.1), (x + 1.0, 1.6), (x + 0.12, 1.6), (x, 1.1)], closed=True, width=1.0, fill=tint(WOOD, 0.45))
        for y in (0.85, 1.35):
            c.segment((x + 0.04, y), (x + 1.08, y), width=0.8)
    words(c, 3.35, 2.03, "much " + F["CO2"] + " in the air")
    person(c, 11.6, g, 1.75, phone=True)
    person(c, 9.9, g, 1.75)
    words(c, 10.75, 5.75, "stay out and call", color=MARK)
    c.segment((7.6, g), (7.6, g + 1.0), width=1.0)
    c.segment((5.0, g), (5.0, g + 1.0), width=1.0)
    c.segment((5.0, g + 0.85), (7.6, g + 0.85), width=2.0, color="#B3261E")
    words(c, 6.3, g + 1.3, "nobody goes down", color="#B3261E")
    words(c, 2.4, g + 0.5, "outside")
