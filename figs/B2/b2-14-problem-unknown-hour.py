"""B2, Chapter 14, problem unknown hour."""

from _b2_14 import big, page

from chb.figlib import FULL, figure

H = 3.5


@figure("b2-14-problem-unknown-hour", size=(FULL, H), kind="map",
        alt="The map of metabolism without a title. Wide are the way from glycogen to glucose 6-phosphate, glycolysis, the way to lactate, the way to the acetyl group, the citric acid cycle, the chain, the synthase, and the street from fat to the acetyl group.")
def f(c):
    page(c, FULL, H)
    big(c, ("glycolysis", "fermentation", "to-acetyl", "circle", "fats", "trays", "electrons", "protons", "synthase"), one=(("food", 2), ("store", 1)))
