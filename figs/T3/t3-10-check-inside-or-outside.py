"""T3, Chapter 10, fig:lca-check-inside. A bakery for a check question."""

from _t3 import GREY, dotted_box, page, tint, words
from _t3_10 import lorry, mill

from chb.figlib import figure


@figure("t3-10-check-inside-or-outside", size=(5.3, 3.2), kind="drawing",
        alt="A dotted line round a bakery with an oven. Six things stand round it, each with a letter: A the flour, B the power for the oven, C the lunch of the baker, D the lorry that brings the flour, E the building of the road, F the bag round the bread.")
def fig(c):
    page(c, 5.3, 3.2)
    mill(c, 6.73, 4.3, 1.4)
    words(c, 6.73, 2.75, "bakery")
    dotted_box(c, 4.7, 2.2, 8.76, 5.75)
    rows = ((2.2, 6.9, "A  the flour"), (6.73, 6.9, "B  power for the oven"), (11.3, 6.9, "C  the baker's lunch"), (2.2, 1.2, "D  the lorry with the flour"), (6.73, 1.2, "E  building the road"), (11.3, 1.2, "F  the bag for the bread"))
    for x, y, t in rows:
        words(c, x + (0.35 if x < 3 else 0), y, t)
    lorry(c, 2.3, 2.6, 0.9)
    c.segment((0.3, 2.1), (4.2, 2.1), color=GREY, width=0.9)
    words(c, 11.0, 4.1, ["service:", "1000 loaves", "at the door"])
