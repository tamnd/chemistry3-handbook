"""T3, Chapter 8, fig:dgr-one-bag-four-places. The compostable bag in four places, after a study of three years and a European rule."""

from _t3 import GONE, GREY, WATER, page, says, words
from _t3_08 import MUD, clock, left, rule

from chb.figlib import FULL, figure


@figure("t3-08-one-bag-four-places", size=(FULL, 3.0), kind="drawing",
        alt="Four clocks. Hung in the open air the bag was in pieces after 9 months. In the soil it was still there after 27 "
            "months. In the sea it was gone within 3 months. For hot compost the rule asks for 90 percent in 6 months.")
def views(c):
    page(c, FULL, 3.0)
    PLACES = ((1.8, "in the sea", 3, ["gone within", "3 months"], WATER), (5.1, "in the soil", 27, ["still there after", "27 months"], MUD), (8.4, "in the open air", 9, ["in pieces after", "9 months"], GREY), (11.7, "in hot compost", 6, ["the rule asks for", "90 percent in", "6 months"], GONE))
    for x, name, months, what, ink in PLACES:
        words(c, x, 6.7, name, colour=ink)
        clock(c, x, 4.75, 1.1, min(months / 27, 0.999), colour=ink)
        words(c, x, 2.9 - 0.2 * (len(what) - 2), what)
    c.segment((10.05, 1.6), (10.05, 7.0), color="light", width=0.8)
    words(c, 5.1, 1.35, "one full round is 27 months", colour="mutedtext")
    says(c, 13.2, 0.5, "measured on the left, a rule on the right")
