"""B2, Chapter 14, morning map."""

from _b2_14 import big, page

from chb.figlib import FULL, figure

H = 3.5


@figure("b2-14-morning-map", size=(FULL, H), kind="map",
        alt="The map of metabolism. Wide are the way from glycogen to glucose 6-phosphate and out as sugar, the way up from pyruvate, the street from fat to the acetyl group, the citric acid cycle and the chain. A thin street leads to ketone bodies.")
def f(c):
    page(c, FULL, H)
    m = big(c, ("back", "fats", "trays", "electrons", "protons", "synthase"), one=(("food", 2), ("store", 1), ("circle", 0), ("circle", 1)), thin=(("ketones", 0), ("amino-carbon", 1)))
    m.word("store", "shrinks", "below", "#BE123C")
