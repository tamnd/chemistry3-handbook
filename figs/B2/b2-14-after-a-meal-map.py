"""B2, Chapter 14, after a meal map."""

from _b2_14 import big, page, words

from chb.figlib import FULL, figure

H = 3.5


@figure("b2-14-after-a-meal-map", size=(FULL, H), kind="map",
        alt="The map of metabolism of this volume. Wide are the way from sugar to glucose 6-phosphate and into glycogen, glycolysis, the way to the acetyl group, the citric acid cycle, the respiratory chain and the synthase, and the street from fat to its store.")
def f(c):
    page(c, FULL, H)
    m = big(c, ("glycolysis", "to-acetyl", "circle", "trays", "electrons", "protons", "synthase"), one=(("food", 1), ("store", 0), ("food", 2)))
    m.word("store", "grows", "below", "#15803D")
    words(c, 11.8, 7.7, "to the store", "#15803D", pos="right")
