"""T3, Chapter 3, fig:cta-three-factors. The bar of all that goes in is cut three times."""

from _t3 import GONE, GREY, MASS, page, says, words
from _t3_03 import SPARE, bar

from chb.figlib import figure


@figure("t3-03-three-factors", size=(5.3, 3.3), kind="drawing",
        alt="Four bars under each other, each shorter than the one above, for the example with letters. All that goes in: 200 grams. Without the excess: 150. The atoms with a place in the product: 120. Without the lost molecules: 108. The part that is cut away each time is hatched, with 50, 30 and 12 grams.")
def factors(c):
    page(c, 5.3, 3.3)
    cuts = [("all that goes in", 200, ""), ("without the excess", 200 * SPARE, r"times 0.75"), ("atoms with a place", 200 * SPARE * 0.8, r"times 0.80"), ("after the losses", 200 * SPARE * 0.8 * 0.9, r"times 0.90")]
    k = 8.0 / 200
    before = None
    for i, (name, m, factor) in enumerate(cuts):
        y = 6.5 - 1.6 * i
        words(c, 0.25, y + 0.4, name, pos="right")
        bar(c, 4.2, y, m * k, 0.75, MASS)
        words(c, 4.2 + m * k / 2, y + 0.38, f"{m:.0f} g")
        if before:
            bar(c, 4.2 + m * k, y, (before - m) * k, 0.75, GONE, hatch=True)
            words(c, 4.2 + before * k + 0.15, y + 0.38, f"{before - m:.0f} g", pos="right", colour=GONE)
            words(c, 0.25, y - 0.02, factor, pos="right", colour="mutedtext")
            c.segment((4.2 + before * k, y + 0.75), (4.2 + before * k, y + 1.6), color=GREY, width=0.6, dash="dotted")
        before = m
    words(c, 4.2, 1.1, "product", pos="right", colour=MASS)
    says(c, 13.2, 0.35, "computed for the example with letters")
