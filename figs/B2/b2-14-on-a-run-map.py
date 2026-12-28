"""B2, Chapter 14, on a run map."""

from _b2_14 import big, page

from chb.figlib import FULL, figure

H = 3.5


@figure("b2-14-on-a-run-map", size=(FULL, H), kind="map",
        alt="The map of metabolism. Wide are the way from glycogen to glucose 6-phosphate, glycolysis, the way to lactate, the way to the acetyl group, the citric acid cycle, the respiratory chain, the synthase, and the street from fat over fatty acids to the acetyl group.")
def f(c):
    page(c, FULL, H)
    m = big(c, ("glycolysis", "fermentation", "to-acetyl", "circle", "fats", "trays", "electrons", "protons", "synthase"), one=(("food", 2), ("store", 1)))
    m.word("store", "shrinks", "below", "#BE123C")
