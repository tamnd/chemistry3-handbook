"""T3, Chapter 10, fig:lca-two-roads. Two roads to one medicine, six boxes and three boxes without a name."""

from _t3 import GREY, MASS, box, link, page, says, words
from _t3_10 import ROADS

from chb.figlib import figure


@figure("t3-10-two-roads-as-boxes", size=(5.3, 3.2), kind="drawing",
        alt="Two rows of empty boxes with numbers. The older road has six boxes, the newer one three. Each box has 90 percent under it. On the left the formulas that go in, 515.0 and 266.3 grams for one mole; on the right the same product, 206.3 grams.")
def fig(c):
    page(c, 5.3, 3.2)
    for y, name, title in ((5.6, "older", "older road"), (2.7, "newer", "road of 1992")):
        n = ROADS[name]["steps"]
        words(c, 0.4, y + 1.15, title, pos="right")
        first = box(c, 1.5, y, 2.2, 1.0, ["goes in", f"{ROADS[name]['in']:.1f} g"], colour=MASS)
        last = box(c, 12.0, y, 2.2, 1.0, ["product", "206.3 g"], colour=MASS, strong=True)
        step = 7.7 / n
        old = first
        for i in range(n):
            b = box(c, 2.9 + step * (i + 0.5), y, 0.75, 0.75, str(i + 1))
            words(c, 2.9 + step * (i + 0.5), y - 0.68, "90\\%", colour="mutedtext")
            link(c, old, b)
            old = b
        link(c, old, last)
    says(c, 13.2, 0.5, "our yield; masses for one mole on paper, from formulas")
