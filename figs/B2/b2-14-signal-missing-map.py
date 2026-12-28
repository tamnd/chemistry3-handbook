"""B2, Chapter 14, signal missing map."""

from _b2_14 import CLOSED, big, page, rise, words

from chb.figlib import FULL, figure

H = 3.5


@figure("b2-14-signal-missing-map", size=(FULL, H), kind="map",
        alt="The map of metabolism. The way of sugar into the cell is barred: doors closed. Wide are the way from glycogen, the way up and out as sugar, and the street from fat over the acetyl group to ketone bodies. Red arrows point up at sugar, fatty acids and ketone bodies. Words: this needs a doctor.")
def f(c):
    page(c, FULL, H)
    m = big(c, ("back", "fats", "trays", "electrons", "protons", "synthase"), one=(("food", 2), ("store", 1), ("circle", 0), ("circle", 1), ("ketones", 0)), thin=(("amino-carbon", 1),))
    m.word("store", "shrinks", "below", CLOSED)
    c.segment((6.75, 7.82), (7.45, 7.82), color=CLOSED, width=3.4)
    words(c, 6.6, 7.82, "doors closed", CLOSED, pos="left")
    for x, y in ((8.55, 8.28), (12.95, 7.1), (12.95, 5.85)):
        rise(c, x, y)
    words(c, 0.4, 0.55, "This needs a doctor.", CLOSED, pos="right")
